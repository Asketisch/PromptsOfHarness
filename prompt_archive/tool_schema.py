"""Unified static Tool IR extractor and standardized Markdown renderer across harnesses."""
from __future__ import annotations

import ast
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
import json
from pathlib import PurePosixPath
import re

from . import pystatic
from .common import (
    JS_STRING_RE,
    decode_js_string,
    decode_js_string_expr,
    dump_frontmatter,
    extract_balanced,
    read_utf8,
    slugify,
)


Reader = Callable[[str], bytes | None]


@dataclass
class ToolParam:
    name: str
    param_type: str = 'string'
    required: bool | str = False
    default: str = '-'
    description: str = ''


@dataclass
class ToolSpecIR:
    tool: str
    harness: str
    source_path: str
    evidence_paths: list[str] = field(default_factory=list)
    schema_origin: str = 'static-source'
    output_contract: str = 'unstructured-text'
    description_sections: list[tuple[str, str]] = field(default_factory=list)
    input_params: list[ToolParam] = field(default_factory=list)
    raw_input_schema: str = ''
    raw_input_lang: str = 'json'
    output_summary: list[str] = field(default_factory=list)
    raw_output_schema: str = ''
    raw_output_lang: str = 'json'
    variants_guidance: list[str] = field(default_factory=list)
    models: list[str] = field(default_factory=list)
    target: tuple[str, str] | None = None


def _escape_cell(text: str) -> str:
    return ' '.join(str(text).split()).replace('|', '\\|')


def _format_type(prop: dict) -> str:
    typ = prop.get('type')
    if isinstance(typ, list):
        t = ' | '.join(str(x) for x in typ)
    elif typ:
        t = str(typ)
    elif 'anyOf' in prop:
        t = ' | '.join(_format_type(sub) for sub in prop['anyOf'] if isinstance(sub, dict))
    elif 'enum' in prop:
        t = 'enum'
    else:
        t = 'any'
    if 'enum' in prop and isinstance(prop['enum'], list):
        vals = ', '.join(f'`{v}`' for v in prop['enum'][:8])
        if len(prop['enum']) > 8:
            vals += ', ...'
        t = f'{t} ({vals})'
    return t


def params_from_json_schema(schema: dict) -> list[ToolParam]:
    """Convert JSON Schema properties + required array into ToolParam list."""
    props = schema.get('properties')
    if not isinstance(props, dict):
        return []
    req = set(schema.get('required') or []) if isinstance(schema.get('required'), list) else set()
    params: list[ToolParam] = []
    for name, meta in props.items():
        if not isinstance(meta, dict):
            continue
        default = json.dumps(meta['default'], ensure_ascii=False) if 'default' in meta else '-'
        params.append(ToolParam(
            name=str(name),
            param_type=_format_type(meta),
            required=(name in req or meta.get('required') is True),
            default=default,
            description=str(meta.get('description', '')),
        ))
    return params


def _split_top_level_fields(obj_body: str) -> list[tuple[str, str]]:
    """Split `{ key: expr, ... }` top-level fields respecting nested braces/brackets/strings."""
    fields: list[tuple[str, str]] = []
    i, n = 0, len(obj_body)
    while i < n:
        while i < n and (obj_body[i].isspace() or obj_body[i] == ','):
            i += 1
        if obj_body.startswith('//', i):
            nl = obj_body.find('\n', i)
            i = n if nl < 0 else nl + 1
            continue
        if obj_body.startswith('/*', i):
            end = obj_body.find('*/', i + 2)
            i = n if end < 0 else end + 2
            continue
        if i >= n:
            break
        key_m = re.match(r'''(?:"([^"]+)"|'([^']+)'|([A-Za-z0-9_$]+))\s*:''', obj_body[i:])
        if not key_m:
            nl = obj_body.find('\n', i)
            i = n if nl < 0 else nl + 1
            continue
        key = key_m[1] or key_m[2] or key_m[3]
        i += key_m.end()
        val_start = i
        depth = 0
        while i < n:
            ch = obj_body[i]
            if ch in ('"', "'", '`'):
                q = ch
                i += 1
                while i < n:
                    if obj_body[i] == '\\':
                        i += 2
                        continue
                    if obj_body[i] == q:
                        break
                    i += 1
            elif ch in ('{', '(', '['):
                depth += 1
            elif ch in ('}', ')', ']'):
                if depth == 0:
                    break
                depth -= 1
            elif ch == ',' and depth == 0:
                break
            i += 1
        fields.append((key, obj_body[val_start:i].strip()))
        if i < n and obj_body[i] == ',':
            i += 1
    return fields


def _infer_zod_type(expr: str) -> str:
    if 'z.enum([' in expr:
        m = re.search(r'z\.enum\(\[([^\]]+)\]', expr)
        vals = ', '.join(s.strip().strip('"\'') for s in m[1].split(',')) if m else ''
        return f'enum ({vals})' if vals else 'enum'
    if 'z.array(' in expr:
        return 'array'
    if 'z.boolean(' in expr:
        return 'boolean'
    if 'z.number(' in expr or 'z.coerce.number(' in expr:
        return 'integer' if '.int(' in expr else 'number'
    if 'z.record(' in expr or 'z.object(' in expr:
        return 'object'
    if 'z.union(' in expr:
        return 'union'
    return 'string'


def params_from_zod(source: str, block: str) -> list[ToolParam]:
    """Parse top-level keys inside `z.object({ ... })`."""
    inner = block[1:-1] if block.startswith('{') and block.endswith('}') else block
    params: list[ToolParam] = []
    for key, expr in _split_top_level_fields(inner):
        if key.startswith('...'):
            continue
        req = '.optional(' not in expr and '.nullish(' not in expr and '.default(' not in expr
        def_m = re.search(r'\.default\(([^)]+)\)', expr)
        default = def_m[1].strip() if def_m else '-'
        desc = ''
        dm = re.search(r'\.describe\(\s*(' + JS_STRING_RE.pattern + r'(?:\s*\+\s*' + JS_STRING_RE.pattern + r')*)\s*\)', expr)
        if dm:
            desc = decode_js_string_expr(dm[1])
        params.append(ToolParam(
            name=key,
            param_type=_infer_zod_type(expr),
            required=req,
            default=default,
            description=desc,
        ))
    return params


def params_from_typebox(block: str) -> list[ToolParam]:
    """Parse top-level keys inside TypeBox `Type.Object({ ... })`."""
    inner = block[1:-1] if block.startswith('{') and block.endswith('}') else block
    params: list[ToolParam] = []
    for key, expr in _split_top_level_fields(inner):
        req = not ('Type.Optional(' in expr)
        if 'Type.Integer(' in expr:
            typ = 'integer'
        elif 'Type.Number(' in expr:
            typ = 'number'
        elif 'Type.Boolean(' in expr:
            typ = 'boolean'
        elif 'Type.Array(' in expr:
            typ = 'array'
        elif 'StringEnum(' in expr:
            typ = 'enum'
        else:
            typ = 'string'
        desc_m = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r'(?:\s*\+\s*' + JS_STRING_RE.pattern + r')*)', expr)
        desc = decode_js_string_expr(desc_m[1]) if desc_m else ''
        def_m = re.search(r'default:\s*([^,\n\}]+)', expr)
        default = def_m[1].strip() if def_m else '-'
        params.append(ToolParam(name=key, param_type=typ, required=req, default=default, description=desc))
    return params


def params_from_dsl(block: str) -> list[ToolParam]:
    """Parse DeepSeek `parameters: { key: { type, required, description, ... } }`."""
    inner = block[1:-1] if block.startswith('{') and block.endswith('}') else block
    params: list[ToolParam] = []
    for key, expr in _split_top_level_fields(inner):
        if not expr.startswith('{'):
            continue
        typ_m = re.search(r"type:\s*['\"]([^'\"]+)['\"]", expr)
        req = bool(re.search(r'required:\s*true\b', expr))
        desc_m = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', expr)
        desc = decode_js_string_expr(desc_m[1]) if desc_m else ''
        params.append(ToolParam(
            name=key,
            param_type=typ_m[1] if typ_m else 'string',
            required=req,
            default='-',
            description=desc,
        ))
    return params


def render_tool_markdown(spec: ToolSpecIR) -> str:
    """Render standardized Tool Markdown with Input table, Output contract, and variants."""
    evidence = list(dict.fromkeys([spec.source_path, *spec.evidence_paths]))
    fm: dict[str, object] = {
        'tool': spec.tool,
        'harness': spec.harness,
        'source_path': spec.source_path,
        'evidence_paths': evidence if evidence != [spec.source_path] else None,
        'schema_origin': spec.schema_origin,
        'output_contract': spec.output_contract,
        'models': spec.models or None,
    }
    lines = [dump_frontmatter(fm), '', f'# `{spec.tool}`', '']

    lines.extend(['## 1. Description（模型可见描述）', ''])
    if spec.description_sections:
        for heading, text in spec.description_sections:
            if heading and len(spec.description_sections) > 1:
                lines.extend([f'### {heading}', ''])
            lines.extend([text.strip(), ''])
    else:
        lines.extend(['*(No static literal description extracted; see upstream source.)*', ''])

    lines.extend(['## 2. Input Schema（入参）', ''])
    if spec.input_params:
        lines.extend([
            '| Parameter | Type | Required | Default | Description |',
            '| --- | --- | --- | --- | --- |',
        ])
        for p in spec.input_params:
            req_str = 'Yes' if p.required is True else ('No' if p.required is False else str(p.required))
            lines.append(
                f'| `{p.name}` | `{p.param_type}` | {req_str} | `{_escape_cell(p.default)}` | {_escape_cell(p.description)} |'
            )
        lines.append('')
    else:
        lines.extend(['*(No parameters or schema dynamically composed at runtime.)*', ''])

    if spec.raw_input_schema.strip():
        lines.extend([
            '<details>',
            '<summary>Raw Input Schema / Source Contract</summary>',
            '',
            f'```{spec.raw_input_lang}',
            spec.raw_input_schema.strip(),
            '```',
            '',
            '</details>',
            '',
        ])

    lines.extend(['## 3. Output / Return Contract（出参 / 返回语义）', ''])
    if spec.output_summary:
        for bullet in spec.output_summary:
            lines.append(f'- {bullet}')
        lines.append('')
    else:
        lines.extend([f'- Contract kind: `{spec.output_contract}`', ''])
    if spec.raw_output_schema.strip():
        lines.extend([
            '<details>',
            '<summary>Raw Output Schema / Return Definition</summary>',
            '',
            f'```{spec.raw_output_lang}',
            spec.raw_output_schema.strip(),
            '```',
            '',
            '</details>',
            '',
        ])

    if spec.variants_guidance:
        lines.extend(['## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）', ''])
        for note in spec.variants_guidance:
            lines.extend([note.strip(), ''])

    return '\n'.join(lines).rstrip() + '\n'


def _ir_to_record(spec: ToolSpecIR) -> dict:
    summary = ' '.join((spec.description_sections[0][1] if spec.description_sections else '').split())
    if len(summary) > 160:
        summary = summary[:157] + '...'
    rec: dict = {
        'category': 'tools',
        'name': slugify(spec.tool),
        'tool': spec.tool,
        'rel_path': f'{slugify(spec.tool)}.md',
        'text': render_tool_markdown(spec),
        'source_path': spec.source_path,
        'evidence_paths': list(dict.fromkeys([spec.source_path, *spec.evidence_paths])),
        'schema_origin': spec.schema_origin,
        'output_contract': spec.output_contract,
        'description': summary or f'{spec.harness} `{spec.tool}` tool specification.',
    }
    if spec.target:
        rec['target_vendor'], rec['target_harness'] = spec.target
    rec['_tool_spec'] = spec
    return rec


def _merge_tool_specs(specs: list[ToolSpecIR]) -> list[ToolSpecIR]:
    """Merge multi-variant or multi-snapshot definitions sharing a tool slug."""
    grouped: dict[tuple[tuple[str, str] | None, str], list[ToolSpecIR]] = defaultdict(list)
    for spec in specs:
        grouped[(spec.target, slugify(spec.tool))].append(spec)
    merged: list[ToolSpecIR] = []
    for _, items in sorted(grouped.items(), key=lambda kv: (str(kv[0][0]), kv[0][1])):
        primary = items[0]
        seen_desc = {text.strip() for _, text in primary.description_sections if text.strip()}
        for other in items[1:]:
            primary.evidence_paths = list(dict.fromkeys([*primary.evidence_paths, other.source_path, *other.evidence_paths]))
            for m in other.models:
                if m not in primary.models:
                    primary.models.append(m)
            for heading, text in other.description_sections:
                t = text.strip()
                if t and t not in seen_desc:
                    seen_desc.add(t)
                    primary.description_sections.append((heading, t))
            if not primary.input_params and other.input_params:
                primary.input_params = other.input_params
            if not primary.raw_input_schema and other.raw_input_schema:
                primary.raw_input_schema = other.raw_input_schema
                primary.raw_input_lang = other.raw_input_lang
            if not primary.raw_output_schema and other.raw_output_schema:
                primary.raw_output_schema = other.raw_output_schema
                primary.raw_output_lang = other.raw_output_lang
                primary.output_contract = other.output_contract
            for s in other.output_summary:
                if s not in primary.output_summary:
                    primary.output_summary.append(s)
            for g in other.variants_guidance:
                if g not in primary.variants_guidance:
                    primary.variants_guidance.append(g)
        merged.append(primary)
    return merged


# ---------------------------------------------------------------------------
# Per-harness static tool extractors
# ---------------------------------------------------------------------------

def _extract_codex_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    specs: list[ToolSpecIR] = []
    consts: dict[str, str] = {}
    for p in paths:
        if p.endswith('.rs') and ('codex-rs/core/src/tools/' in p or 'codex-rs/tools/src/' in p or p == 'codex-rs/protocol/src/models.rs'):
            for cm in re.finditer(r'\bconst ([A-Z0-9_]+):\s*&str\s*=\s*"([a-z0-9_]+)"', read_utf8(read_blob, p)):
                consts[cm[1]] = cm[2]

    rust_tool_re = re.compile(
        r'ResponsesApiTool\s*\{(?P<body>[\s\S]*?)\n\s*\}',
    )
    prop_re = re.compile(
        r'\(\s*"([a-z0-9_]+)"\.to_string\(\),\s*JsonSchema::(string|boolean|number|integer|array|object)\(([\s\S]*?)\)\s*,?\s*\)',
    )
    for path in sorted(paths):
        if not path.startswith('codex-rs/core/src/tools/handlers/') or not path.endswith('_spec.rs'):
            continue
        if path.endswith('/test_sync_spec.rs'):
            continue
        full_src = read_utf8(read_blob, path)
        # Exclude `#[cfg(test)]` blocks so unit-test wire assertions aren't parsed as separate specs.
        src = full_src.split('#[cfg(test)]', 1)[0]
        for match in rust_tool_re.finditer(src):
            body = match['body']
            nm = re.search(r'name:\s*(?:"([a-z0-9_]+)"|([A-Z0-9_]+))\.to_string\(\)', body)
            if not nm:
                continue
            tool_name = nm[1] or consts.get(nm[2], nm[2].lower())
            desc_text = ''
            dm = re.search(r'description:\s*(?:r(#*)"([\s\S]*?)"\1|"((?:\\.|[^"\\])*)")', body)
            if dm:
                desc_text = dm[2] if dm[2] is not None else decode_js_string('"' + dm[3] + '"')
            else:
                dm2 = re.search(r'description:\s*([^\n]+)', body)
                if dm2:
                    desc_text = f'Dynamically constructed: `{dm2[1].strip()}`'
            # Extract parameters block & JsonSchema::* properties in enclosing function.
            fn_start = src.rfind('\nfn ', 0, match.start())
            if fn_start < 0:
                fn_start = src.rfind('pub(crate) fn ', 0, match.start())
            fn_scope = src[max(0, fn_start):match.end()]
            req_m = re.search(r'(?:required\b[\s\S]*?|JsonSchema::object\([^,]+,\s*Some\()\s*vec!\[([^\]]+)\]', fn_scope)
            req_set = set(re.findall(r'"([a-z0-9_]+)"', req_m[1])) if req_m else set()
            params: list[ToolParam] = []
            for pm in prop_re.finditer(fn_scope):
                pname, ptype, pbody = pm.groups()
                pdesc_m = re.search(r'"((?:\\.|[^"\\])*)"', pbody)
                pdesc = decode_js_string('"' + pdesc_m[1] + '"') if pdesc_m else ''
                params.append(ToolParam(name=pname, param_type=ptype, required=(pname in req_set), description=pdesc))
            out_m = re.search(r'output_schema:\s*Some\(\s*([a-z0-9_]+)\(\)', body)
            out_raw = ''
            out_contract = 'unstructured-text'
            out_summary = ['Returns text / responses output items without a separate output JSON schema.']
            if out_m:
                out_contract = 'structured-output-schema'
                fn_pat = re.search(rf'fn {re.escape(out_m[1])}\([^\)]*\)\s*->\s*Value\s*\{{([\s\S]*?)\n\}}', src)
                if fn_pat:
                    out_raw = fn_pat[0]
                    out_summary = [f'Explicit Rust `output_schema` function `{out_m[1]}()` attached to `ResponsesApiTool`.']
            strict_m = re.search(r'strict:\s*(true|false)', body)
            variants = []
            if strict_m:
                variants.append(f'- `strict`: `{strict_m[1]}` (`codex-rs/core/src/tools/spec_plan.rs` controls runtime gating).')
            specs.append(ToolSpecIR(
                tool=tool_name,
                harness='codex',
                source_path=path,
                evidence_paths=['codex-rs/core/src/tools/spec_plan.rs'],
                schema_origin='rust-json-schema',
                output_contract=out_contract,
                description_sections=[(tool_name, desc_text)],
                input_params=params,
                raw_input_schema=fn_scope.strip(),
                raw_input_lang='rust',
                output_summary=out_summary,
                raw_output_schema=out_raw,
                raw_output_lang='rust',
                variants_guidance=variants,
            ))
    return specs


def _extract_zcode_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    handlers_dir = 'apps/zcode-cli/packages/core/src/tool/handlers/'
    contracts_dir = 'apps/zcode-cli/packages/contracts/src/tools/'
    read_contract = read_utf8(read_blob, contracts_dir + 'read.ts')
    lines_m = re.search(r'^export const READ_DEFAULT_MAX_LINES = ([0-9_]+);$', read_contract, re.M)
    default_lines = str(int(lines_m[1].replace('_', ''))) if lines_m else '2000'

    handler_map = {
        'read.ts': ('read', 'READ_PROVIDER_DESCRIPTION', 'read.ts'),
        'write.ts': ('write', 'WRITE_PROVIDER_DESCRIPTION', 'write.ts'),
        'edit.ts': ('edit', 'EDIT_PROVIDER_DESCRIPTION', 'edit.ts'),
        'bash-prompt.ts': ('bash', None, 'bash.ts'),
        'glob.ts': ('glob', 'GLOB_TOOL_DESCRIPTION', 'glob.ts'),
        'grep.ts': ('grep', 'GREP_TOOL_DESCRIPTION', 'grep.ts'),
        'ask-user-question.ts': ('ask_user_question', 'ASK_USER_QUESTION_DESCRIPTION', 'ask-user-question.ts'),
        'plan-mode-prompts.ts': ('plan_mode', 'ENTER_PLAN_MODE_PROVIDER_DESCRIPTION', 'plan-mode.ts'),
        'skill.ts': ('skill', None, 'skill.ts'),
        'todo.ts': ('todo_write', None, 'todo.ts'),
        'node-repl.ts': ('node_repl', None, 'node-repl.ts'),
        'agent.ts': ('agent', None, 'agent.ts'),
        '../search/description.ts': ('tool_search', 'NATIVE_TOOL_SEARCH_DESCRIPTION', 'tool-search.ts'),
    }
    specs: list[ToolSpecIR] = []
    for rel_h, (tool_name, desc_const, contract_file) in handler_map.items():
        h_path = 'apps/zcode-cli/packages/core/src/tool/search/description.ts' if rel_h.startswith('../') else handlers_dir + rel_h
        h_src = read_utf8(read_blob, h_path)
        if not h_src:
            continue
        if desc_const:
            h_src_clean = h_src.replace('${READ_DEFAULT_MAX_LINES}', default_lines)
            dm = re.search(rf'(?:export )?const {desc_const}\s*=\s*([\s\S]*?)[;,]', h_src_clean)
            desc = decode_js_string_expr(dm[1]) if dm else ''
        else:
            dm = re.search(rf'description\s*[:=]\s*({JS_STRING_RE.pattern})', h_src)
            desc = decode_js_string(dm[1]) if dm else ''

        c_path = contracts_dir + contract_file
        c_src = read_utf8(read_blob, c_path)
        search_src = c_src + '\n' + h_src
        params: list[ToolParam] = []
        raw_in = ''
        zm = re.search(r'(?:export )?const\s+\w*Input\w*Schema\s*=\s*z\s*\.\s*object\(', search_src)
        if not zm:
            zm = re.search(r'\w+\s*=\s*z\s*\.\s*object\(', search_src)
        if zm:
            bal = extract_balanced(search_src, zm.end() - 1, '(', ')')
            if bal:
                raw_in = f'z.object{bal[0]}'
                inner_b = bal[0][1:-1]
                if inner_b.strip().startswith('{'):
                    params = params_from_zod(search_src, inner_b.strip())
        # Also include extended PDF / schema variants if present (e.g. ReadProviderPdfInputSchema)
        ext_m = re.search(r'(\w+Schema)\.extend\(\{', search_src)
        if ext_m:
            bal_e = extract_balanced(search_src, ext_m.end() - 1, '{', '}')
            if bal_e:
                params.extend(params_from_zod(search_src, bal_e[0]))
                raw_in += f'\n\n// Extended:\n{ext_m[1]}.extend({bal_e[0]})'

        out_summary: list[str] = []
        raw_out = ''
        out_contract = 'structured-and-rendered'
        # Extract *Output interfaces/Zod schemas or format*Output functions
        om = re.search(r'export const \w*OutputSchema\s*=[\s\S]{1,1200}?;', c_src)
        if om:
            raw_out = om[0]
            out_summary.append('Structured Zod `*OutputSchema` defined in `@zcode/contracts`.')
        if not raw_out:
            types_out = re.findall(r'export interface \w*Output\s*\{[\s\S]*?\n\}', c_src)
            if types_out:
                raw_out = '\n\n'.join(types_out)
                names = [re.search(r'interface (\w+)', t)[1] for t in types_out]
                out_summary.append(f'Typed output contract interfaces: {", ".join(f"`{n}`" for n in names)}.')
        fmt_matches = re.findall(r'function (format\w+|stringify\w+)\(', h_src)
        if fmt_matches:
            out_summary.append(f'Model content formatters (`ModelMessageContent`): {", ".join(f"`{f}()`" for f in fmt_matches)}.')
        if not out_summary:
            out_summary.append('Returns `ToolResult` with model content and optional UI metadata (`partialViewNotice` / diff).')
            out_contract = 'tool-result-with-metadata'

        specs.append(ToolSpecIR(
            tool=tool_name,
            harness='zcode',
            source_path=h_path,
            evidence_paths=[c_path] if c_src else [],
            schema_origin='zod-contract',
            output_contract=out_contract,
            description_sections=[(tool_name, desc)] if desc else [],
            input_params=params,
            raw_input_schema=raw_in,
            raw_input_lang='ts',
            output_summary=out_summary,
            raw_output_schema=raw_out,
            raw_output_lang='ts',
        ))
    return specs


def _extract_genai_super_tools(
    harness: str,
    read_blob: Reader,
    paths: list[str],
    skip_slugs: set[str] | None = None,
) -> list[ToolSpecIR]:
    """Extract `BaseDeclarativeTool` subclasses via `super(name, display, desc, Kind.X, schema)`."""
    consts: dict[str, str] = {}
    for p in ('packages/core/src/tools/definitions/base-declarations.ts', 'packages/core/src/tools/tool-names.ts'):
        s = read_utf8(read_blob, p)
        if 'export const ToolNames =' in s:
            s = s.split('export const ToolDisplayNames =', 1)[0]
        for m in re.finditer(r"([A-Z0-9_]+)\s*[:=]\s*['\"]([^'\"]+)['\"]", s):
            consts.setdefault(m[1], m[2])

    skip = skip_slugs or set()
    specs: list[ToolSpecIR] = []
    for path in sorted(paths):
        if not path.startswith('packages/core/src/tools/') or not path.endswith('.ts'):
            continue
        if PurePosixPath(path).stem.endswith(('.test', '.spec')) or '/__' in path:
            continue
        src = read_utf8(read_blob, path)
        for sm in re.finditer(r'\bsuper\(', src):
            bal_call = extract_balanced(src, sm.end() - 1, '(', ')')
            if not bal_call:
                continue
            args = _split_top_level_args(bal_call[0][1:-1])
            if len(args) < 5 or 'Kind.' not in args[3]:
                continue
            raw_name, _display, raw_desc, kind_expr, schema_expr = args[:5]
            if '.Name' in raw_name:
                nm = re.search(
                    r"static readonly Name(?:: string)?\s*=\s*(?:['\"]([a-z0-9_]+)['\"]|(?:[A-Za-z0-9_]+\.)?([A-Z][A-Z0-9_]+)\s*;)",
                    src,
                )
                if nm:
                    tool_name = nm[1] or consts.get(nm[2], nm[2].lower())
                else:
                    tool_name = consts.get(raw_name.split('.')[-1], PurePosixPath(path).stem.replace('-', '_'))
            else:
                tool_name = consts.get(raw_name.split('.')[-1], PurePosixPath(path).stem.replace('-', '_'))
            if path.endswith(('tool-registry.ts', 'tools.ts', 'mcp-tool.ts')) and not raw_desc.startswith(('"', "'", '`')):
                continue
            if slugify(tool_name) in skip:
                continue

            if raw_desc and raw_desc[0] in ('"', "'", '`'):
                desc = decode_js_string(raw_desc)
            else:
                fn_name = raw_desc.split('(', 1)[0].strip()
                fm = re.search(rf'function {re.escape(fn_name)}[\s\S]*?return (`(?:\\[\s\S]|[^`\\])*`);', src)
                if fm:
                    desc = decode_js_string(fm[1])
                else:
                    const_m = re.search(rf'const {re.escape(fn_name)}\s*=\s*(' + JS_STRING_RE.pattern + r')', src)
                    desc = decode_js_string(const_m[1]) if const_m else f'Dynamically built via `{raw_desc}`.'

            raw_schema = schema_expr if schema_expr.startswith('{') else ''
            params: list[ToolParam] = []
            if raw_schema:
                pm = re.search(r'properties:\s*\{', raw_schema)
                if pm:
                    pbal = extract_balanced(raw_schema, pm.end() - 1, '{', '}')
                    rm = re.search(r'required:\s*\[([^\]]*)\]', raw_schema)
                    req_set = set(re.findall(r"['\"]([a-z0-9_]+)['\"]", rm[1])) if rm else set()
                    if pbal:
                        for key, expr in _split_top_level_fields(pbal[0][1:-1]):
                            k = consts.get(key, key)
                            dm = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', expr)
                            tm = re.search(r"type:\s*(\[[^\]]+\]|['\"][A-Za-z.]+['\"]|[A-Za-z.]+)", expr)
                            raw_t = tm[1].strip("'\"") if tm else 'string'
                            if '.' in raw_t and not raw_t.startswith('['):
                                raw_t = raw_t.split('.')[-1].lower()
                            params.append(ToolParam(
                                name=k,
                                param_type=raw_t,
                                required=(k in req_set),
                                description=decode_js_string(dm[1]) if dm else '',
                            ))

            specs.append(ToolSpecIR(
                tool=tool_name,
                harness=harness,
                source_path=path,
                schema_origin='genai-declaration',
                output_contract='llm-content-and-display',
                description_sections=[(tool_name, desc)],
                input_params=params,
                raw_input_schema=raw_schema,
                raw_input_lang='ts',
                output_summary=['`BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).'],
                variants_guidance=[f'- Tool Kind: `{kind_expr}`'],
            ))
    return specs


def _extract_gemini_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    snap_path = 'packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap'
    snap = read_utf8(read_blob, snap_path)
    specs: list[ToolSpecIR] = []
    impl_files = {p: read_utf8(read_blob, p) for p in paths if p.startswith('packages/core/src/tools/') and p.endswith('.ts') and not p.endswith('.test.ts')}

    snap_header_re = re.compile(
        r'^exports\[`coreTools snapshots for specific models > Model: ([a-z0-9.-]+) '
        r'> snapshot for tool: ([a-z0-9_]+) 1`\] = `\n\{',
        re.M,
    )
    for m in snap_header_re.finditer(snap):
        model, snap_tool = m[1], m[2]
        obj_res = extract_balanced(snap, m.end() - 1, '{', '}')
        if not obj_res:
            continue
        raw_js = obj_res[0]
        cleaned = raw_js.replace(r'\`', '`')
        cleaned_json = re.sub(r',(\s*[}\]])', r'\1', cleaned)
        parsed = None
        try:
            parsed = json.loads(cleaned_json)
        except ValueError:
            parsed = None
        canonical = 'activate_skill' if snap_tool in ('activate_skill_empty', 'activate_skill_single') else snap_tool
        desc = parsed.get('description', '') if isinstance(parsed, dict) else ''
        schema = parsed.get('parametersJsonSchema', {}) if isinstance(parsed, dict) else {}
        if not desc:
            dm = re.search(r'"description":\s*"((?:[^"\\]|\\.)*)"', raw_js)
            desc = decode_js_string('"' + dm[1] + '"') if dm else ''
        params = params_from_json_schema(schema) if isinstance(schema, dict) else []

        tool_key = parsed.get('name', canonical) if isinstance(parsed, dict) else canonical
        ev = []
        out_summary = [
            'Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).',
        ]
        for ipath, isrc in impl_files.items():
            if f"'{tool_key}'" in isrc or f'"{tool_key}"' in isrc or snap_tool.replace('_', '-') in ipath:
                if 'llmContent' in isrc or 'returnDisplay' in isrc:
                    ev.append(ipath)
                    if 'llmContent' in isrc:
                        out_summary.append(f'`llmContent` & `returnDisplay` constructed in `{ipath}`.')
                    break

        specs.append(ToolSpecIR(
            tool=tool_key,
            harness='gemini-cli',
            source_path=snap_path,
            evidence_paths=ev,
            schema_origin='genai-declaration',
            output_contract='llm-content-and-display',
            description_sections=[(f'Model: `{model}` ({snap_tool})', desc)],
            input_params=params,
            raw_input_schema=json.dumps(schema, indent=2, ensure_ascii=False) if isinstance(schema, dict) and schema else cleaned,
            raw_input_lang='json',
            output_summary=out_summary,
            models=[model],
            variants_guidance=[f'- Snapshot variant `{snap_tool}` captured under model `{model}`.'],
        ))

    snap_names = {slugify(s.tool) for s in specs}
    specs.extend(_extract_genai_super_tools('gemini-cli', read_blob, list(impl_files), skip_slugs=snap_names))
    return specs


def _extract_kimi_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    md_files = [
        p for p in paths
        if (p.startswith('packages/agent-core-v2/src/agent/tools/') or p.startswith('packages/agent-core-v2/src/features/'))
        and '/tools/' in p and p.endswith('.md')
    ]
    ts_files = [p for p in paths if '/tools/' in p and p.endswith('.ts') and not p.endswith('.test.ts')]
    specs: list[ToolSpecIR] = []
    by_dir: dict[str, list[str]] = defaultdict(list)
    for p in md_files:
        by_dir[str(PurePosixPath(p).parent)].append(p)

    for folder, mds in sorted(by_dir.items()):
        mds_sorted = sorted(mds)
        primary_md = mds_sorted[0]
        sibling_ts = sorted(t for t in ts_files if str(PurePosixPath(t).parent) == folder)
        # Merge TS Zod Input/Output schemas in this folder
        combined_ts = '\n'.join(read_utf8(read_blob, t) for t in sibling_ts)
        tool_name = PurePosixPath(folder).name
        if tool_name == 'tools':
            tool_name = PurePosixPath(primary_md).stem

        descs = [(PurePosixPath(m).stem, read_utf8(read_blob, m)) for m in mds_sorted]
        params: list[ToolParam] = []
        raw_in = ''
        zm = re.search(r'(?:export const |const )\w*InputSchema\s*=\s*z\s*\.\s*object\(', combined_ts)
        if not zm:
            zm = re.search(r'parameters\s*[:=]\s*z\s*\.\s*object\(', combined_ts)
        if zm:
            bal = extract_balanced(combined_ts, zm.end() - 1, '(', ')')
            if bal:
                raw_in = f'z.object{bal[0]}'
                if bal[0][1:-1].strip().startswith('{'):
                    params = params_from_zod(combined_ts, bal[0][1:-1].strip())

        out_summary = []
        raw_out = ''
        om = re.search(r'(?:export const |const )\w*OutputSchema\s*=\s*z\.object\(', combined_ts)
        if om:
            bal_o = extract_balanced(combined_ts, om.end() - 1, '(', ')')
            if bal_o:
                raw_out = f'z.object{bal_o[0]}'
                out_summary.append('Zod `*OutputSchema` declared alongside tool definition.')
        if 'renderToolResultForModel' in combined_ts:
            out_summary.append('Model content formatted via `renderToolResultForModel(...)`.')
        if not out_summary:
            out_summary.append('Returns `ExecutableToolResult` rendered for model & UI.')

        specs.append(ToolSpecIR(
            tool=tool_name,
            harness='kimi-code',
            source_path=primary_md,
            evidence_paths=[*mds_sorted[1:], *sibling_ts],
            schema_origin='markdown-and-zod',
            output_contract='structured-and-rendered' if raw_out else 'tool-result-with-metadata',
            description_sections=descs,
            input_params=params,
            raw_input_schema=raw_in,
            raw_input_lang='ts',
            output_summary=out_summary,
            raw_output_schema=raw_out,
            raw_output_lang='ts',
        ))
    return specs


def _split_top_level_args(call_body: str) -> list[str]:
    """Split a balanced `(a, b, c)` call inner text into top-level argument expressions."""
    args: list[str] = []
    depth = 0
    start = 0
    i, n = 0, len(call_body)
    while i < n:
        c = call_body[i]
        if c in ('"', "'", '`'):
            q = c
            i += 1
            while i < n:
                if call_body[i] == '\\':
                    i += 2
                    continue
                if call_body[i] == q:
                    break
                i += 1
        elif call_body.startswith('//', i):
            nl = call_body.find('\n', i)
            i = n if nl < 0 else nl
        elif c in ('{', '(', '['):
            depth += 1
        elif c in ('}', ')', ']'):
            depth -= 1
        elif c == ',' and depth == 0:
            args.append(call_body[start:i].strip())
            start = i + 1
        i += 1
    if call_body[start:].strip():
        args.append(call_body[start:].strip())
    return args


def _extract_qwen_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    return _extract_genai_super_tools('qwen-code', read_blob, paths)


def _extract_deepseek_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    # Collect systemPrompt.section('tool:...') guidance by tool name
    guidance_by_tool: dict[str, list[str]] = defaultdict(list)
    specs: list[ToolSpecIR] = []

    for path in sorted(paths):
        if not re.fullmatch(r'packages/[^/]+/tool-[^/]+/src/[^/]+\.ts', path):
            continue
        if path.endswith(('.test.ts', '.spec.ts')):
            continue
        src = read_utf8(read_blob, path)
        for gm in re.finditer(
            r"ctx\.systemPrompt\.section\(\{\s*name:\s*['\"]tool:([a-z0-9_:-]+)['\"][\s\S]*?text:[\s\S]*?('(?:\\.|[^'])*'|`(?:\\[\s\S]|[^`\\])*`)",
            src,
        ):
            tname = gm[1].split(':')[0]
            guidance_by_tool[tname].append(f'Section `tool:{gm[1]}` (`{path}`):\n\n{decode_js_string(gm[2])}')

        for dm in re.finditer(r'defineTool\(\s*\{', src):
            bal = extract_balanced(src, dm.end() - 1, '{', '}')
            if not bal:
                continue
            body = bal[0]
            nm = re.search(r"name:\s*['\"]([a-zA-Z0-9_-]+)['\"]", body)
            if not nm:
                continue
            tname = nm[1]
            descm = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', body)
            desc = decode_js_string(descm[1]) if descm else ''
            pm = re.search(r'parameters:\s*\{', body)
            params: list[ToolParam] = []
            raw_in = ''
            if pm:
                pbal = extract_balanced(body, pm.end() - 1, '{', '}')
                if pbal:
                    raw_in = pbal[0]
                    params = params_from_dsl(raw_in)
            om = re.search(r'output:\s*\{', body)
            raw_out = ''
            out_contract = 'unstructured-text'
            out_summary = ['Renders text observation to model.']
            if om:
                obal = extract_balanced(body, om.end() - 1, '{', '}')
                if obal:
                    raw_out = obal[0]
                    out_contract = 'structured-and-rendered'
                    out_summary = ['Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.']
            specs.append(ToolSpecIR(
                tool=tname,
                harness='deepseek-harness',
                source_path=path,
                schema_origin='dsl',
                output_contract=out_contract,
                description_sections=[(f'{PurePosixPath(path).parent.parent.name}', desc)],
                input_params=params,
                raw_input_schema=raw_in,
                raw_input_lang='ts',
                output_summary=out_summary,
                raw_output_schema=raw_out,
                raw_output_lang='ts',
            ))

    # Merge replay snapshot JSON schemas without duplicating files
    for snap_path in sorted(paths):
        if not re.fullmatch(r'snapshots/session/[^/]+/tool-schemas\.expected\.json', snap_path):
            continue
        data = json.loads(read_utf8(read_blob, snap_path) or '{}')
        for tool in data.get('initial', []):
            tname = tool.get('name')
            if not tname:
                continue
            schema = tool.get('parameters', {})
            specs.append(ToolSpecIR(
                tool=tname,
                harness='deepseek-harness',
                source_path=snap_path,
                schema_origin='dsl',
                description_sections=[(f'Replay ({PurePosixPath(snap_path).parent.name})', tool.get('description', ''))],
                input_params=params_from_json_schema(schema) if isinstance(schema, dict) else [],
                raw_input_schema=json.dumps(schema, indent=2, ensure_ascii=False) if isinstance(schema, dict) else '',
                variants_guidance=[f'- Included in initial session snapshot `{snap_path}`.'],
            ))

    for spec in specs:
        if spec.tool in guidance_by_tool:
            spec.variants_guidance.extend(guidance_by_tool[spec.tool])
    return specs


def _extract_grok_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    specs: list[ToolSpecIR] = []
    # Also load xai-tool-types structs for output/input contract enrichment
    type_sources = {
        PurePosixPath(p).stem: read_utf8(read_blob, p)
        for p in paths
        if p.startswith('crates/common/xai-tool-types/src/') and p.endswith('.rs')
    }
    for path in sorted(paths):
        if '/xai-grok-tools/src/implementations/' not in path or not path.endswith('.rs'):
            continue
        p = PurePosixPath(path)
        if p.stem.endswith(('_test', '_tests')) or '/tests/' in path:
            continue
        src = read_utf8(read_blob, path)
        tool_label = p.parent.name if p.stem in ('mod', 'types') else p.stem
        toolset = p.parts[p.parts.index('implementations') + 1] if 'implementations' in p.parts else 'default'
        if tool_label in ('grok_build', 'grok_build_concise', 'grok_build_hashline', 'opencode', 'implementations'):
            continue

        descs: list[tuple[str, str]] = []
        ret_re = re.compile(r'fn description_template\(&self\) -> &str \{\s*(?:r(\#*)"([\s\S]*?)"\1|("(?:\\.|[^"\\])*"))\s*\}')
        for m in ret_re.finditer(src):
            val = m[2] if m[2] is not None else decode_js_string(m[3])
            descs.append((toolset, val))
        for m in re.finditer(r'(?m)^\s*(?:pub(?:\([^\n]*\))? )?const (\w*DESCRIPTION\w*):\s*&str\s*=\s*r(\#*)"([\s\S]*?)"\2\s*;', src):
            descs.append((f'{toolset} ({m[1]})', m[3]))
        if not descs:
            continue

        # Parse `#[derive(...)] pub struct ...Input` / `Args` fields for parameters
        params: list[ToolParam] = []
        raw_structs: list[str] = []
        for sm in re.finditer(r'(?:#\[[^\]]+\]\s*)*pub struct (\w+(?:Args|Input|Params))\s*\{([\s\S]*?)\n\}', src):
            raw_structs.append(sm[0])
            for fm in re.finditer(r'(?:(?:///[^\n]*\n)\s*)*pub (\w+):\s*([^,\n]+),', sm[2]):
                fname, ftype = fm[1], fm[2].strip()
                req = not ftype.startswith('Option<')
                doc_lines = re.findall(r'///\s?(.*)', fm[0])
                params.append(ToolParam(
                    name=fname, param_type=ftype, required=req, description=' '.join(doc_lines),
                ))

        raw_out = ''
        type_src = type_sources.get(tool_label, '')
        out_m = re.search(r'(?:#\[[^\]]+\]\s*)*pub struct \w*Output\s*\{[\s\S]*?\n\}', type_src or src)
        if out_m:
            raw_out = out_m[0]

        specs.append(ToolSpecIR(
            tool=tool_label,
            harness='grok-build',
            source_path=path,
            schema_origin='rust-schemars',
            output_contract='structured-output-schema' if raw_out else 'tool-result-with-metadata',
            description_sections=descs,
            input_params=params,
            raw_input_schema='\n\n'.join(raw_structs),
            raw_input_lang='rust',
            output_summary=['Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.' if raw_out else 'Returns structured `ToolOutput` text/metadata.'],
            raw_output_schema=raw_out,
            raw_output_lang='rust',
            variants_guidance=[f'- Toolset implementation variant: `{toolset}` (`{path}`).'],
        ))
    return specs


def _extract_mimo_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    prefix = 'packages/cli/src/tool/'
    specs: list[ToolSpecIR] = []
    for path in sorted(paths):
        if not path.startswith(prefix) or not path.endswith('.ts'):
            continue
        if path.endswith(('.test.ts', '.spec.ts')):
            continue
        src = read_utf8(read_blob, path)
        dm = re.search(r'Tool\.define\(\s*[\'"]([a-z0-9_-]+)[\'"]', src)
        if not dm:
            continue
        tname = dm[1]
        source_dir = str(PurePosixPath(path).parent)
        imports = re.findall(r'from\s+[\'"]\./([^\'"]+\.txt)[\'"]', src)
        ev = []
        descs: list[tuple[str, str]] = []
        for imp in imports:
            tp = f'{source_dir}/{imp}'
            if txt := read_utf8(read_blob, tp):
                ev.append(tp)
                descs.append((imp, txt))
        if not descs:
            # Inline joined description like skill-search.ts / mcp-tool-search.ts
            for lm in re.finditer(r'(?:description|DESCRIPTION|MCP_TOOL_USE_DESCRIPTION)\s*[:=]\s*(\[[\s\S]*?\]\.join\("\\n"\)|' + JS_STRING_RE.pattern + r')', src):
                descs.append((tname, decode_js_string_expr(lm[1])))
        if not descs:
            desc_fallback = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', src)
            if desc_fallback:
                descs.append((tname, decode_js_string(desc_fallback[1])))

        params: list[ToolParam] = []
        raw_in = ''
        pm = re.search(r'(?:(?:export )?const (?:[Pp]arameters|\w*Parameters)|parameters:)\s*(?:=\s*)?z\s*\.\s*object\(', src)
        if pm:
            bal = extract_balanced(src, pm.end() - 1, '(', ')')
            if bal:
                raw_in = f'z.object{bal[0]}'
                if bal[0][1:-1].strip().startswith('{'):
                    params = params_from_zod(src, bal[0][1:-1].strip())

        out_summary = ['Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.']
        specs.append(ToolSpecIR(
            tool=tname,
            harness='mimo-code',
            source_path=path,
            evidence_paths=ev,
            schema_origin='zod-contract',
            output_contract='tool-result-with-metadata',
            description_sections=descs,
            input_params=params,
            raw_input_schema=raw_in,
            raw_input_lang='ts',
            output_summary=out_summary,
        ))
    return specs


def _extract_pi_style_tools(harness: str, read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    """Unified extractor for TypeBox-based Pi derivatives (`minimax-code` and `step-code`)."""
    specs: list[ToolSpecIR] = []
    tool_rules: dict[str, str] = {}
    if harness == 'step-code':
        app = read_utf8(read_blob, 'packages/coding-agent/src/step/system-prompt.ts')
        rules_m = re.search(r'^const TOOL_RULES(?::[^\n=]*)?\s*=\s*\{\n([\s\S]*?)^\};', app, re.M)
        if rules_m:
            for r in re.finditer(rf'^[ \t]*(\w+):\s*({JS_STRING_RE.pattern}),', rules_m[1], re.M):
                tool_rules[r[1]] = decode_js_string(r[2])

    for path in sorted(paths):
        if harness == 'minimax-code':
            if path == 'packages/agent-modules/goal/src/tool-defs.ts':
                src = read_utf8(read_blob, path)
                pat = re.compile(r'(?m)^export const \w+ToolDef = \{\s*\n\s*name:\s*[\'"]([a-z_]+)[\'"],(?P<body>[\s\S]*?)^\} as const')
                for m in pat.finditer(src):
                    tname, body = m[1], m['body']
                    dm = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', body)
                    desc = decode_js_string(dm[1]) if dm else ''
                    tm = re.search(r'Type\.Object\(\{', body)
                    params = []
                    raw_in = ''
                    if tm:
                        bal = extract_balanced(body, tm.end() - 1, '{', '}')
                        if bal:
                            raw_in = f'Type.Object({bal[0]})'
                            params = params_from_typebox(bal[0])
                    specs.append(ToolSpecIR(
                        tool=tname, harness=harness, source_path=path, schema_origin='typebox',
                        output_contract='tool-result-with-metadata',
                        description_sections=[(tname, desc)], input_params=params,
                        raw_input_schema=raw_in, raw_input_lang='ts',
                        output_summary=['Returns `{ content, details }` structured goal result.'],
                    ))
                continue
            if not re.fullmatch(r'third_party/pi-mono/packages/coding-agent/src/core/tools/[^/]+\.ts', path):
                continue
        else:
            if path.endswith('/features/subagent/tool-description.ts'):
                src = read_utf8(read_blob, path)
                lines = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(src) if m[0].startswith(('"', "'", '`'))]
                if lines:
                    specs.append(ToolSpecIR(
                        tool='subagent',
                        harness='step-code',
                        source_path=path,
                        schema_origin='typebox',
                        output_contract='llm-content-and-display',
                        description_sections=[('subagent', '\n'.join(lines))],
                        output_summary=['Subagent tool delegation result returned to parent agent.'],
                        variants_guidance=[f'- **Step Appendix Rule (`TOOL_RULES[subagent]`)**: {tool_rules["subagent"]}'] if 'subagent' in tool_rules else [],
                    ))
                continue
            if not (re.fullmatch(r'packages/coding-agent/src/core/tools/[^/]+\.ts', path)
                    or path.endswith(('/step/search-web-tool.ts', '/features/plan-mode-tools.ts'))):
                continue

        if path.endswith('/tool-definition-wrapper.ts'):
            continue
        src = read_utf8(read_blob, path)
        if not src:
            continue
        # Handle files defining one or more named tools with Type.Object schema + description
        name_m = re.search(r'\bname\s*:\s*[\'"]([a-z0-9_]+)[\'"]', src)
        tname = name_m[1] if name_m else PurePosixPath(path).stem
        desc_scope = src[name_m.start():] if name_m else src
        dm = re.search(r'(?:^|[,{])\s*description\s*:\s*(' + JS_STRING_RE.pattern + r'(?:\s*\+\s*' + JS_STRING_RE.pattern + r')*)', desc_scope, re.M)
        if not dm:
            dm = re.search(r'(?:^|[,{])\s*description\s*:\s*(' + JS_STRING_RE.pattern + r'(?:\s*\+\s*' + JS_STRING_RE.pattern + r')*)', src, re.M)
        desc = decode_js_string_expr(dm[1]) if dm else ''
        if not desc and path.endswith('/step/search-web-tool.ts'):
            desc = tname
        if not desc:
            continue
        tm = re.search(r'Type\.Object\(\s*\{', src)
        params: list[ToolParam] = []
        raw_in = ''
        if tm:
            bal = extract_balanced(src, tm.end() - 1, '{', '}')
            if bal:
                raw_in = f'Type.Object({bal[0]})'
                params = params_from_typebox(bal[0])
        dm_iface = re.search(r'export interface (\w*Details)\s*\{', src)
        raw_out = ''
        if dm_iface:
            bal_o = extract_balanced(src, dm_iface.end() - 1, '{', '}')
            raw_out = f'export interface {dm_iface[1]} {bal_o[0]}' if bal_o else ''
        out_summary = ['Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).']
        guidance = []
        if tname in tool_rules:
            guidance.append(f'- **Step Appendix Rule (`TOOL_RULES[{tname}]`)**: {tool_rules[tname]}')
        specs.append(ToolSpecIR(
            tool=tname,
            harness=harness,
            source_path=path,
            evidence_paths=['packages/coding-agent/src/step/system-prompt.ts'] if tname in tool_rules else [],
            schema_origin='typebox',
            output_contract='llm-content-and-display',
            description_sections=[(tname, desc)],
            input_params=params,
            raw_input_schema=raw_in,
            raw_input_lang='ts',
            output_summary=out_summary,
            raw_output_schema=raw_out,
            raw_output_lang='ts',
            variants_guidance=guidance,
        ))
    return specs


# ---------------------------------------------------------------------------
# Mistral Vibe: Python `BaseTool` subclasses with Pydantic argument models
# ---------------------------------------------------------------------------

VIBE_TOOLS_DIR = 'vibe/core/tools/builtins/'
VIBE_PROMPT_DIR = VIBE_TOOLS_DIR + 'prompts/'
VIBE_HARNESS = 'mistral-vibe'

PY_TYPE_NAMES = {
    'str': 'string', 'int': 'number', 'float': 'number', 'bool': 'boolean',
    'list': 'array', 'dict': 'object', 'tuple': 'array', 'set': 'array',
    'ToolPath': 'string', 'StrictBool': 'boolean', 'StrictInt': 'number',
    'StrictStr': 'string', 'Any': 'any', 'None': 'null',
}
PY_LITERAL_TYPES = {str: 'string', int: 'number', float: 'number', bool: 'boolean'}


def _vibe_type_name(annotation: ast.AST) -> str:
    """Map a Python annotation onto the JSON-schema type name used in the table."""
    if isinstance(annotation, ast.Name):
        return PY_TYPE_NAMES.get(annotation.id, annotation.id)
    if isinstance(annotation, ast.Attribute):
        return PY_TYPE_NAMES.get(annotation.attr, annotation.attr)
    if isinstance(annotation, ast.Constant):
        if annotation.value is None:
            return 'null'
        return PY_LITERAL_TYPES.get(type(annotation.value), 'any')
    if isinstance(annotation, ast.Subscript):
        origin = ast.unparse(annotation.value)
        if origin == 'Literal':
            return 'enum'
        if origin == 'Annotated':
            elements = annotation.slice.elts if isinstance(annotation.slice, ast.Tuple) else [annotation.slice]
            return _vibe_type_name(elements[0]) if elements else 'any'
        return PY_TYPE_NAMES.get(origin, origin)
    if isinstance(annotation, ast.BinOp) and isinstance(annotation.op, ast.BitOr):
        parts = [_vibe_type_name(annotation.left), _vibe_type_name(annotation.right)]
        return ' | '.join(dict.fromkeys(part for part in parts if part != 'null'))
    if isinstance(annotation, ast.Tuple):
        return 'array'
    return 'any'


def _vibe_default_text(node: ast.AST, constants: dict[str, ast.AST]) -> str:
    """Render a default value, resolving module-level constants where possible."""
    if isinstance(node, ast.Constant):
        if node.value is None:
            return 'null'
        if isinstance(node.value, str):
            return json.dumps(node.value, ensure_ascii=False)
        if isinstance(node.value, bool):
            return 'true' if node.value else 'false'
        return str(node.value)
    if isinstance(node, ast.Name):
        resolved = constants.get(node.id)
        if resolved is not None and resolved is not node:
            return _vibe_default_text(resolved, constants)
        return node.id
    if isinstance(node, ast.List):
        return json.dumps([ast.literal_eval(item) for item in node.elts], ensure_ascii=False, default=str)
    return ast.unparse(node)


def _vibe_fields(class_def: ast.ClassDef, constants: dict[str, ast.AST]) -> list[ToolParam]:
    """Convert a Pydantic model class into the shared ToolParam list."""
    params: list[ToolParam] = []
    for name, annotation, value in pystatic.class_fields(class_def):
        description = ''
        default = '-'
        required = True
        if isinstance(value, ast.Call):
            keywords = {kw.arg: kw.value for kw in value.keywords if kw.arg}
            if 'description' in keywords:
                description = pystatic.literal_text(keywords['description'])
            if 'default' in keywords:
                required = False
                default = _vibe_default_text(keywords['default'], constants)
            elif 'default_factory' in keywords:
                required = False
                default = 'default_factory'
        elif value is not None:
            required = False
            default = _vibe_default_text(value, constants)
        params.append(ToolParam(
            name=name,
            param_type=_vibe_type_name(annotation),
            required=required,
            default=default,
            description=description,
        ))
    return params


def _vibe_class_source(source: str, class_def: ast.ClassDef) -> str:
    """Return the verbatim source of a model class, for the raw contract block."""
    segment = ast.get_source_segment(source, class_def)
    return segment or ''


def _vibe_tool_name(class_def: ast.ClassDef) -> str:
    """Mirror `BaseTool.get_name()`: the class name in snake_case.

    Several classes override `get_name()` to publish a fixed name, so the
    override wins over the derived one.
    """
    for node in class_def.body:
        if not isinstance(node, ast.FunctionDef) or node.name != 'get_name':
            continue
        for statement in node.body:
            if (
                isinstance(statement, ast.Return)
                and isinstance(statement.value, ast.Constant)
                and isinstance(statement.value.value, str)
            ):
                return statement.value.value
    return re.sub(r'(?<!^)(?=[A-Z])', '_', class_def.name).lower()


def _vibe_description(
    read_blob: Reader,
    class_def: ast.ClassDef,
    module_stem: str,
    paths: set[str],
) -> tuple[str, str]:
    """Resolve the model-visible description and the file it came from."""
    attributes = pystatic.class_attributes(class_def)
    bases = pystatic.class_bases(class_def)

    prompt_path_node = attributes.get('prompt_path')
    if prompt_path_node is not None:
        # The override is a `Path` expression ending in the prompt file name;
        # the leading components name the builtin prompt directory.
        literals = [
            node.value for node in ast.walk(prompt_path_node)
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
        ]
        if literals:
            filename = literals[0]
            path = VIBE_PROMPT_DIR + filename
            text = read_utf8(read_blob, path)
            if text.strip():
                return text.strip(), path

    if any('DescriptionOnlyPromptMixin' in base for base in bases):
        description = pystatic.literal_text(attributes['description']) if 'description' in attributes else ''
        return description.strip(), ''

    path = VIBE_PROMPT_DIR + module_stem + '.md'
    if path in paths:
        text = read_utf8(read_blob, path)
        if text.strip():
            return text.strip(), path

    description = pystatic.literal_text(attributes['description']) if 'description' in attributes else ''
    return description.strip(), ''


class _VibeToolIndex:
    """Static index of the builtin tool modules, their classes and their imports.

    Several tools inherit their argument and result models from a class in
    another builtin module (`GitBashOutput` extends `BashOutput`), so the
    models are resolved through the import graph rather than per file.
    """

    def __init__(self, read_blob: Reader, paths: list[str]):
        self.sources: dict[str, str] = {}
        self.classes: dict[str, tuple[str, ast.ClassDef]] = {}
        self.imports: dict[str, dict[str, str]] = {}
        for path in sorted(paths):
            if not path.startswith(VIBE_TOOLS_DIR) or not path.endswith('.py'):
                continue
            relative = path[len(VIBE_TOOLS_DIR):]
            if '/' in relative or relative.startswith('_'):
                continue
            source = read_utf8(read_blob, path)
            if not source:
                continue
            self.sources[path] = source
            for name, class_def in pystatic.class_definitions(source).items():
                self.classes.setdefault(name, (path, class_def))
            self.imports[path] = _vibe_imports(source)

    def model_class(self, name: str, prefer: str) -> tuple[str, ast.ClassDef] | None:
        """Find a model class, preferring the module it was reached through."""
        source = self.sources.get(prefer)
        if source:
            class_def = pystatic.class_definitions(source).get(name)
            if class_def is not None:
                return prefer, class_def
        found = self.classes.get(name)
        return found if found else None

    def tool_models(self, module_path: str, class_name: str) -> tuple[str, str] | None:
        """Resolve the (args, result) model names of a tool class through its bases."""
        seen: set[tuple[str, str]] = set()
        pending = [(module_path, class_name)]
        while pending:
            path, name = pending.pop(0)
            if (path, name) in seen:
                continue
            seen.add((path, name))
            source = self.sources.get(path)
            if source is None:
                continue
            definitions = pystatic.class_definitions(source)
            class_def = definitions.get(name)
            if class_def is None:
                continue
            arguments = pystatic.type_arguments(source, name)
            if len(arguments) >= 2:
                return arguments[0], arguments[1]
            for base in class_def.bases:
                if not isinstance(base, ast.Name):
                    continue
                if base.id in definitions:
                    pending.append((path, base.id))
                    continue
                imported = self.imports.get(path, {}).get(base.id)
                if imported and imported in self.sources:
                    pending.append((imported, base.id))
        return None


def _vibe_imports(source: str) -> dict[str, str]:
    """Map an imported name to the builtin module it comes from."""
    result: dict[str, str] = {}
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.ImportFrom) or not node.module or node.level:
            continue
        if not node.module.startswith('vibe.core.tools.builtins.'):
            continue
        module_path = node.module.replace('.', '/') + '.py'
        for alias in node.names:
            result[alias.asname or alias.name] = module_path
    return result


def _extract_mistral_vibe_tools(read_blob: Reader, paths: list[str]) -> list[ToolSpecIR]:
    """Extract the builtin Vibe tools from their Python `BaseTool` subclasses."""
    tracked = set(paths)
    index = _VibeToolIndex(read_blob, paths)
    specs: list[ToolSpecIR] = []
    for path in sorted(index.sources):
        source = index.sources[path]
        module_stem = path[len(VIBE_TOOLS_DIR):-3]
        constants = pystatic.module_assignments(source)

        for class_name, class_def in pystatic.class_definitions(source).items():
            models = index.tool_models(path, class_name)
            if models is None:
                continue
            args_name, result_name = models

            description, description_path = _vibe_description(
                read_blob, class_def, module_stem, tracked,
            )

            args_model = index.model_class(args_name, path)
            result_model = index.model_class(result_name, path)
            input_params = (
                _vibe_fields(args_model[1], pystatic.module_assignments(index.sources[args_model[0]]))
                if args_model else []
            )
            output_params = (
                _vibe_fields(result_model[1], pystatic.module_assignments(index.sources[result_model[0]]))
                if result_model else []
            )
            raw_input = (
                _vibe_class_source(index.sources[args_model[0]], args_model[1]) if args_model else ''
            )
            raw_output = (
                _vibe_class_source(index.sources[result_model[0]], result_model[1]) if result_model else ''
            )

            evidence = [path]
            if description_path and description_path != path:
                evidence.append(description_path)

            guidance: list[str] = []
            if not description:
                guidance.append('- 工具的模型可见描述由运行时注册表提供，仓库内没有静态文本。')
            if description_path:
                guidance.append(
                    f'- 模型可见描述来自 `{description_path}`，由 `BaseTool.get_full_description()` 读取；'
                    '未连接该文件的工具回退到类上的 `description` 属性。'
                )
            guidance.append('- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。')

            specs.append(ToolSpecIR(
                tool=_vibe_tool_name(class_def),
                harness=VIBE_HARNESS,
                source_path=path,
                evidence_paths=[item for item in evidence if item != path],
                schema_origin='pydantic',
                output_contract='pydantic-result-model',
                description_sections=[(class_name, description)] if description else [],
                input_params=input_params,
                raw_input_schema=raw_input,
                raw_input_lang='python',
                output_summary=[
                    f'返回值模型：`{result_name}`，字段 '
                    + (', '.join(f'`{p.name}`' for p in output_params) if output_params else '（无显式字段）')
                    + '。',
                ] if output_params else [f'返回值模型：`{result_name}`。'],
                raw_output_schema=raw_output,
                raw_output_lang='python',
                variants_guidance=guidance,
            ))
    return specs


def extract_tools(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Extract unified per-tool Markdown files for all official harnesses."""
    adapters = {
        'codex': _extract_codex_tools,
        'zcode': _extract_zcode_tools,
        'gemini-cli': _extract_gemini_tools,
        'kimi-code': _extract_kimi_tools,
        'qwen-code': _extract_qwen_tools,
        'deepseek-harness': _extract_deepseek_tools,
        'grok-build': _extract_grok_tools,
        'mimo-code': _extract_mimo_tools,
        'minimax-code': lambda rb, ps: _extract_pi_style_tools('minimax-code', rb, ps),
        'step-code': lambda rb, ps: _extract_pi_style_tools('step-code', rb, ps),
        'mistral-vibe': _extract_mistral_vibe_tools,
    }
    fn = adapters.get(source_id)
    if not fn:
        return []
    specs = _merge_tool_specs(fn(read_blob, paths))
    return [_ir_to_record(s) for s in specs]
