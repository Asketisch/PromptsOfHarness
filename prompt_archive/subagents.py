"""Extract built-in subagents into paired `subagents/<slug>/{prompt.md,tool-config.md}` files."""
from __future__ import annotations

import ast
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import PurePosixPath
import re
import tomllib

from . import pystatic
from .common import (
    JS_STRING_RE,
    decode_js_string,
    decode_js_string_expr,
    dump_frontmatter,
    extract_balanced,
    parse_frontmatter,
    read_utf8,
    slugify,
)


Reader = Callable[[str], bytes | None]


@dataclass
class SubagentSpec:
    slug: str
    name: str
    harness: str
    source_path: str
    description: str
    prompt_body: str
    evidence_paths: list[str] = field(default_factory=list)
    tools: list[str] | str | None = None
    disallowed_tools: list[str] | None = None
    model: str | None = None
    mode: str | None = None
    read_only: bool | None = None
    extra_config: dict[str, object] = field(default_factory=dict)
    query_template: str | None = None
    input_schema: str | None = None
    output_schema: str | None = None
    notes: list[str] = field(default_factory=list)
    target: tuple[str, str] | None = None


def _split_csv_or_list(value: object) -> list[str] | str | None:
    if value is None:
        return None
    if isinstance(value, list):
        items = [str(item).strip() for item in value if str(item).strip()]
        return '*' if items == ['*'] else items
    text = str(value).strip()
    if not text:
        return None
    if text == '*':
        return '*'
    if text.startswith('All tools except '):
        return text
    return [part.strip() for part in text.split(',') if part.strip()]


def _vibe_enum_values(source: str, class_name: str) -> dict[str, str]:
    """Map the members of a `StrEnum` to their values.

    `StrEnum` members declared with `auto()` carry the lowercased member name
    as their value, which is what the runtime writes into configuration files.
    """
    result: dict[str, str] = {}
    class_def = pystatic.class_definitions(source).get(class_name)
    if class_def is None:
        return result
    for node in class_def.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name):
            continue
        if isinstance(node.value, ast.Call) and ast.unparse(node.value.func) == 'auto':
            result[target.id] = target.id.lower()
        elif isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            result[target.id] = node.value.value
    return result


def _vibe_resolve_ref(expression: str, enum_values: dict[str, str]) -> str:
    """Resolve `Enum.MEMBER` references to the member's value."""
    text = expression.strip()
    if '.' in text:
        member = text.rsplit('.', 1)[1]
        return enum_values.get(member, member)
    return enum_values.get(text, text)


def _render_subagent_pair(spec: SubagentSpec) -> list[dict]:
    """Render standardized prompt.md and tool-config.md records for one built-in subagent."""
    evidence = list(dict.fromkeys([spec.source_path, *spec.evidence_paths]))

    prompt_lines = [f'# `{spec.name}` Subagent Prompt', '']
    if spec.description.strip():
        prompt_lines.extend(['## Trigger / When to Use', '', spec.description.strip(), ''])
    prompt_lines.extend(['## System Prompt', '', spec.prompt_body.strip() or '*(No dedicated system prompt override; inherits or derives from harness defaults.)*', ''])
    if spec.query_template:
        prompt_lines.extend(['## Query Template', '', '```text', spec.query_template.strip(), '```', ''])
    if spec.notes:
        prompt_lines.extend(['## Notes', '', *[f'- {note}' for note in spec.notes], ''])
    prompt_md = '\n'.join(prompt_lines).rstrip() + '\n'

    frontmatter: dict[str, object] = {
        'agent': spec.slug,
        'name': spec.name,
        'harness': spec.harness,
        'source_path': spec.source_path,
        'evidence_paths': evidence if len(evidence) > 1 or evidence != [spec.source_path] else None,
        'mode': spec.mode,
        'model': spec.model,
        'read_only': spec.read_only,
        'tools': spec.tools,
        'disallowed_tools': spec.disallowed_tools,
    }
    for k, v in spec.extra_config.items():
        if v is not None and k not in frontmatter:
            frontmatter[k] = v

    cfg_lines = [
        dump_frontmatter(frontmatter),
        '',
        f'# `{spec.name}` 工具配置（Tool Config）',
        '',
        '| Field | Value |',
        '| --- | --- |',
        f'| Agent | `{spec.name}` |',
        f'| Model Routing | `{spec.model or "inherit / runtime default"}` |',
        f'| Read Only | `{spec.read_only if spec.read_only is not None else "unspecified"}` |',
    ]
    if isinstance(spec.tools, list):
        tools_text = ', '.join(f'`{t}`' for t in spec.tools) if spec.tools else '*(none / empty allowlist)*'
    elif isinstance(spec.tools, str):
        tools_text = f'`{spec.tools}`'
    else:
        tools_text = '*(inherits parent session tools)*'
    cfg_lines.append(f'| Allowed Tools | {tools_text} |')
    if spec.disallowed_tools:
        cfg_lines.append(f'| Disallowed Tools | {", ".join(f"`{t}`" for t in spec.disallowed_tools)} |')
    for k, v in spec.extra_config.items():
        if v is not None:
            cfg_lines.append(f'| {k} | `{v}` |')
    cfg_lines.append('')

    if spec.input_schema:
        cfg_lines.extend(['## Input Schema', '', '```json', spec.input_schema.strip(), '```', ''])
    if spec.output_schema:
        cfg_lines.extend(['## Output Schema / Contract', '', '```ts', spec.output_schema.strip(), '```', ''])

    tool_config_md = '\n'.join(cfg_lines).rstrip() + '\n'

    base_meta: dict = {
        'category': 'subagents',
        'source_path': spec.source_path,
        'evidence_paths': evidence,
        'subagent': spec.slug,
        'description': spec.description.strip() or f'Built-in subagent `{spec.name}`.',
    }
    if spec.target:
        base_meta['target_vendor'], base_meta['target_harness'] = spec.target

    return [
        {**base_meta, 'name': f'{spec.slug}-prompt', 'rel_path': f'{spec.slug}/prompt.md', 'text': prompt_md},
        {**base_meta, 'name': f'{spec.slug}-tool-config', 'rel_path': f'{spec.slug}/tool-config.md', 'text': tool_config_md},
    ]


def _extract_codex(read_blob: Reader) -> list[dict]:
    role_path = 'codex-rs/core/src/agent/role.rs'
    role_src = read_utf8(read_blob, role_path)
    if not role_src:
        return []
    specs: list[SubagentSpec] = []
    # Match both active tuple entries and commented-out built-in `awaiter` entry in role.rs.
    entry_re = re.compile(
        r'(?:(?://\s*)?\(\s*(?:DEFAULT_ROLE_NAME\.to_string\(\)|"([a-z0-9_-]+)"\.to_string\(\))\s*,\s*'
        r'AgentRoleConfig\s*\{(?P<body>[\s\S]*?)\}\s*(?:,\s*)?\))',
    )
    configs_block = role_src[role_src.find('mod built_in'):] if 'mod built_in' in role_src else role_src
    uncommented = '\n'.join(re.sub(r'^(\s*)//\s?', r'\1', ln) for ln in configs_block.splitlines())
    for match in entry_re.finditer(uncommented):
        role_name = match[1] or 'default'
        body = match['body']
        desc_match = re.search(
            r'description:\s*Some\(\s*(?:r(#*)"([\s\S]*?)"\1|"((?:\\.|[^"\\])*)")\.to_string\(\)',
            body,
        )
        desc = ''
        if desc_match:
            desc = desc_match[2] if desc_match[2] is not None else decode_js_string('"' + desc_match[3] + '"')
        cfg_match = re.search(r'config_file:\s*Some\("([^"]+)"', body)
        cfg_file = cfg_match[1] if cfg_match else None
        evidence = [role_path]
        toml_data: dict = {}
        extra: dict[str, object] = {}
        prompt_parts: list[str] = []
        if cfg_file:
            toml_path = f'codex-rs/core/assets/agent/builtins/{cfg_file}'
            toml_raw = read_blob(toml_path)
            if toml_raw is not None:
                evidence.append(toml_path)
                toml_text = toml_raw.decode('utf-8', 'replace')
                if toml_text.strip():
                    toml_data = tomllib.loads(toml_text)
                    prompt_parts.append(str(toml_data.get('developer_instructions', '')).strip())
                else:
                    extra['empty_builtin_toml'] = True
                    prompt_parts.append(
                        f'Built-in TOML override `{toml_path}` is empty in this commit; '
                        'instructions rely on the base model/developer role description in `role.rs`.'
                    )
        if not prompt_parts and desc:
            prompt_parts.append(desc)
        extra['config_file'] = cfg_file
        if role_name == 'awaiter' and '"awaiter"' not in configs_block.replace('//', ''):
            extra['status'] = 'commented-out in role.rs; builtin TOML asset retained'
        elif f'//                     "{role_name}"' in configs_block or '// "awaiter"' in configs_block:
            if role_name == 'awaiter':
                extra['status'] = 'commented-out in role.rs; builtin TOML asset retained'
        for k in ('model_reasoning_effort', 'background_terminal_max_timeout'):
            if k in toml_data:
                extra[k] = toml_data[k]
        specs.append(SubagentSpec(
            slug=slugify(role_name),
            name=role_name,
            harness='codex',
            source_path=role_path,
            evidence_paths=evidence,
            description=desc,
            prompt_body='\n\n'.join(p for p in prompt_parts if p),
            model=str(toml_data['model']) if 'model' in toml_data else None,
            extra_config=extra,
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _ts_const_array(source: str, const_name: str) -> list[str]:
    match = re.search(rf'const {re.escape(const_name)}\s*=\s*\[([\s\S]*?)\]', source)
    if not match:
        return []
    return [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(match[1])]


def _zcode_join_body(source: str, fn_name: str) -> str:
    match = re.search(rf'export function {re.escape(fn_name)}[\s\S]*?return \[([\s\S]*?)\n  \]\.join\("\\n"\)', source)
    if not match:
        return ''
    lines = []
    for raw in match[1].splitlines():
        s = raw.strip()
        if s.startswith('//') or not s:
            continue
        m = re.match(r'^(`(?:\\[\s\S]|[^`\\])*`|"(?:\\.|[^"\\])*"),?$', s)
        if m:
            val = decode_js_string(m[1])
            val = val.replace('${bashReadOnlyCommands}', 'ls, git status, git log, git diff, find, cat, head, tail')
            lines.append(val)
    return '\n'.join(lines)


def _extract_zcode(read_blob: Reader) -> list[dict]:
    root = 'apps/zcode-cli/packages/core/src/subagent/'
    explore_path = root + 'explore.ts'
    explore_tools_path = root + 'explore-tools.ts'
    gp_path = root + 'general-purpose.ts'
    profile_path = root + 'profile.ts'
    common_path = root + 'system-prompt.ts'
    explore_ts = read_utf8(read_blob, explore_path)
    explore_tools_ts = read_utf8(read_blob, explore_tools_path)
    gp_ts = read_utf8(read_blob, gp_path)
    profile_ts = read_utf8(read_blob, profile_path)
    common_ts = read_utf8(read_blob, common_path)
    if not profile_ts:
        return []

    launcher_match = re.search(r'SUBAGENT_LAUNCHER_MESSAGES_NOTE\s*=\s*(' + JS_STRING_RE.pattern + r')', common_ts)
    launcher_note = decode_js_string(launcher_match[1]) if launcher_match else ''
    common_notes = _zcode_join_body(common_ts, 'buildSubagentCommonNotes')
    tail = '\n\n'.join(p for p in (launcher_note, common_notes) if p)

    explore_body = _zcode_join_body(explore_ts, 'buildExploreAgentPrompt')
    explore_tools = _ts_const_array(explore_tools_ts, 'EXPLORE_AGENT_ALLOWED_TOOLS')
    embedded_tools = _ts_const_array(explore_tools_ts, 'EXPLORE_AGENT_EMBEDDED_SEARCH_ALLOWED_TOOLS')
    explore_desc_m = re.search(r'createBuiltInExploreAgentProfile[\s\S]*?description:\s*\n\s*(' + JS_STRING_RE.pattern + r')', profile_ts)
    explore_desc = decode_js_string(explore_desc_m[1]) if explore_desc_m else ''

    gp_body = _zcode_join_body(gp_ts, 'buildGeneralPurposeSystemPrompt')
    gp_desc_m = re.search(r'createBuiltInGeneralPurposeAgentProfile[\s\S]*?description:\s*\n\s*(' + JS_STRING_RE.pattern + r')', profile_ts)
    gp_desc = decode_js_string(gp_desc_m[1]) if gp_desc_m else ''

    specs = [
        SubagentSpec(
            slug='explore',
            name='Explore',
            harness='zcode',
            source_path=explore_path,
            evidence_paths=[explore_tools_path, profile_path, common_path],
            description=explore_desc,
            prompt_body='\n\n'.join(p for p in (explore_body, tail) if p),
            tools=explore_tools or None,
            read_only=True,
            extra_config={
                'color': 'cyan',
                'injectAgentsMd': False,
                'embedded_search_tools': embedded_tools or None,
            },
            notes=[
                'Direct branch exposes Glob/Grep (`EXPLORE_AGENT_ALLOWED_TOOLS`).',
                'Embedded-search branch (`embeddedSearchEnabled=true`) drops Glob/Grep and routes `find`/`grep` via Bash.',
            ],
        ),
        SubagentSpec(
            slug='general-purpose',
            name='general-purpose',
            harness='zcode',
            source_path=gp_path,
            evidence_paths=[profile_path, common_path],
            description=gp_desc,
            prompt_body='\n\n'.join(p for p in (gp_body, tail) if p),
            tools='*',
            read_only=False,
            extra_config={'color': 'blue', 'injectAgentsMd': True},
        ),
    ]
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _gemini_tool_constants(read_blob: Reader) -> dict[str, str]:
    consts: dict[str, str] = {}
    for rel in ('packages/core/src/tools/definitions/base-declarations.ts', 'packages/core/src/tools/tool-names.ts'):
        src = read_utf8(read_blob, rel)
        for m in re.finditer(r"(?:export const |^\s*)([A-Z0-9_]+)\s*=\s*['\"]([^'\"]+)['\"]", src, re.M):
            consts[m[1]] = m[2]
    consts.setdefault('GetInternalDocsTool', 'get_internal_docs')
    return consts


def _extract_gemini(read_blob: Reader) -> list[dict]:
    root = 'packages/core/src/agents/'
    consts = _gemini_tool_constants(read_blob)
    base_decl = 'packages/core/src/tools/definitions/base-declarations.ts'
    files = (
        root + 'codebase-investigator.ts',
        root + 'generalist-agent.ts',
        root + 'cli-help-agent.ts',
        root + 'browser/browserAgentDefinition.ts',
        root + 'skill-extraction-agent.ts',
    )
    specs: list[SubagentSpec] = []
    for path in files:
        src = read_utf8(read_blob, path)
        if not src:
            continue
        name_m = re.search(r"name:\s*(?:BROWSER_AGENT_NAME|'([a-z0-9_]+)')", src)
        agent_name = 'browser_agent' if 'BROWSER_AGENT_NAME' in src and name_m else (name_m[1] if name_m else PurePosixPath(path).stem)
        desc_m = re.search(r'(?:get )?description(?:\(\))?\s*(?::|\{)([\s\S]{1,1200}?)(?:inputConfig:|return `)', src)
        desc = ''
        if desc_m:
            lits = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(desc_m[1])]
            desc = ' '.join(x.strip() for x in lits if x.strip())

        prompt_body = ''
        sp_m = re.search(r'systemPrompt:\s*([\s\S]*?)(?:,\n\s*(?:query|}\s*\)\s*;)|\n\s*\}\s*,)', src)
        if 'buildBrowserSystemPrompt' in src:
            fn_m = re.search(r'function buildBrowserSystemPrompt[\s\S]*?return `([\s\S]*?)`;\n\}', src)
            prompt_body = fn_m[1].strip() if fn_m else ''
        elif 'function buildSystemPrompt' in src:
            fn_m = re.search(r'function buildSystemPrompt[\s\S]*?return \[([\s\S]*?)\n  \]\.join', src)
            if fn_m:
                lines = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(fn_m[1])]
                prompt_body = '\n'.join(lines)
        elif 'getCoreSystemPrompt' in src:
            prompt_body = 'Inherits `getCoreSystemPrompt(context.config, undefined, false, false)` (non-interactive main prompt).'
        elif sp_m:
            raw_sp = sp_m[1].strip()
            parts = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(raw_sp)]
            prompt_body = ''.join(parts)

        query_m = re.search(r'query:\s*([\s\S]*?)(?:,\n\s*(?:systemPrompt|\})|\n\s*\},)', src)
        query_tpl = None
        if query_m:
            q_parts = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(query_m[1])]
            query_tpl = ''.join(q_parts)

        tools: list[str] | str | None = None
        tc_m = re.search(r'toolConfig:\s*\{', src)
        if tc_m:
            bal_tc = extract_balanced(src, tc_m.end() - 1, '{', '}')
            body = bal_tc[0] if bal_tc else ''
            arr_m = re.search(r'tools:\s*\[([\s\S]*?)\]', body)
            if arr_m:
                tools = []
                for raw_item in re.split(r'[,\n]', arr_m[1]):
                    item = raw_item.split('//', 1)[0].strip()
                    if not item:
                        continue
                    new_m = re.match(r'^new ([A-Za-z0-9_]+)\(', item)
                    if new_m:
                        cls = new_m[1]
                        tools.append(consts.get(cls, cls))
                    elif len(item) >= 2 and item[0] in ('"', "'") and item[-1] == item[0]:
                        tools.append(item[1:-1])
                    else:
                        tools.append(consts.get(item, item))
        elif 'get toolConfig()' in src:
            tools = '*'

        model = None
        if "model: 'inherit'" in src:
            model = 'inherit'
        elif 'GEMINI_MODEL_ALIAS_FLASH' in src or 'PREVIEW_GEMINI_FLASH_MODEL' in src:
            model = 'gemini-flash (dynamic alias / preview)'

        turns_m = re.search(r'maxTurns:\s*(\d+)', src)
        mins_m = re.search(r'maxTimeMinutes:\s*(\d+)', src)
        out_schema = None
        sm = re.search(r'const (\w+Schema)\s*=\s*z\.object\(', src)
        if sm:
            bal = extract_balanced(src, sm.end() - 1, '(', ')')
            out_schema = f'{sm[1]} = z.object{bal[0]}' if bal else None
        in_schema = None
        im = re.search(r'inputSchema:\s*\{', src)
        if im:
            bal = extract_balanced(src, im.end() - 1, '{', '}')
            in_schema = bal[0] if bal else None
        specs.append(SubagentSpec(
            slug=slugify(agent_name),
            name=agent_name,
            harness='gemini-cli',
            source_path=path,
            evidence_paths=[base_decl],
            description=desc,
            prompt_body=prompt_body,
            query_template=query_tpl,
            tools=tools,
            model=model,
            read_only=(agent_name in {'codebase_investigator', 'cli_help'}),
            extra_config={
                'maxTurns': int(turns_m[1]) if turns_m else None,
                'maxTimeMinutes': int(mins_m[1]) if mins_m else None,
            },
            input_schema=in_schema,
            output_schema=out_schema,
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_kimi(read_blob: Reader) -> list[dict]:
    profiles_path = 'packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts'
    explore_path = 'packages/agent-core-v2/src/session/agentLifecycle/profile/explore-overlay.md'
    shared_path = 'packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts'
    profiles_src = read_utf8(read_blob, profiles_path)
    explore_md = read_utf8(read_blob, explore_path)
    shared_src = read_utf8(read_blob, shared_path)
    if not profiles_src:
        return []

    prefix_m = re.search(r'TASK_AGENT_ROLE_PREFIX\s*=\s*([\s\S]*?);', shared_src)
    task_prefix = decode_js_string_expr(prefix_m[1]) if prefix_m else ''
    coder_m = re.search(r'const CODER_ROLE =\s*`\$\{TASK_AGENT_ROLE_PREFIX\}\\n\\n`\s*\+\s*([\s\S]*?);\n', profiles_src)
    coder_body = decode_js_string_expr(coder_m[1]) if coder_m else ''
    coder_prompt = f'{task_prefix}\n\n{coder_body}'.strip()
    explore_prompt = f'{task_prefix}\n\n{explore_md.strip()}'.strip()

    tool_lists = {
        name: _ts_const_array(profiles_src, f'{name}_TOOLS')
        for name in ('AGENT', 'CODER', 'EXPLORE')
    }
    specs: list[SubagentSpec] = []
    for block in re.finditer(r'registerAgentProfile\(\{([\s\S]*?)\n\}\);', profiles_src):
        body = block[1]
        name_m = re.search(r"name:\s*'([^']+)'", body)
        desc_m = re.search(r"description:\s*('(?:\\.|[^'])*')", body)
        when_m = re.search(r"whenToUse:\s*\n?\s*('(?:\\.|[^'])*')", body)
        tools_m = re.search(r'tools:\s*([A-Z]+)_TOOLS', body)
        if not name_m:
            continue
        aname = name_m[1]
        role_prompt = {'coder': coder_prompt, 'explore': explore_prompt}.get(
            aname, 'Default primary agent rendering shared `agentProfileCatalog/system.md` template.',
        )
        trigger = decode_js_string(when_m[1]) if when_m else (decode_js_string(desc_m[1]) if desc_m else '')
        specs.append(SubagentSpec(
            slug=slugify(aname),
            name=aname,
            harness='kimi-code',
            source_path=profiles_path,
            evidence_paths=[explore_path, shared_path],
            description=trigger,
            prompt_body=role_prompt,
            tools=tool_lists.get(tools_m[1]) if tools_m else None,
            read_only=('readOnly: true' in body),
            notes=['Rendered via `renderSystemPromptResult(roleAdditional, context, ...)` on top of `system.md`.'],
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_qwen(read_blob: Reader) -> list[dict]:
    path = 'packages/core/src/subagents/builtin-agents.ts'
    tool_names_path = 'packages/core/src/tools/tool-names.ts'
    src = read_utf8(read_blob, path)
    if not src:
        return []
    consts_src = read_utf8(read_blob, tool_names_path)
    consts = {m[1]: m[2] for m in re.finditer(r'([A-Z0-9_]+):\s*[\'"]([^\'"]+)[\'"]', consts_src)}
    # Slice the BUILTIN_AGENTS array body cleanly.
    start = src.find('BUILTIN_AGENTS')
    bracket = src.find('[\n', start)
    bal = extract_balanced(src, bracket, '[', ']')
    if not bal:
        return []
    array_text = bal[0][1:-1]

    specs: list[SubagentSpec] = []
    idx = 0
    while idx < len(array_text):
        brace = array_text.find('{', idx)
        if brace < 0:
            break
        obj_res = extract_balanced(array_text, brace, '{', '}')
        if not obj_res:
            break
        obj_text, idx = obj_res
        if 'DEFAULT_BUILTIN_SUBAGENT_TYPE' in obj_text:
            name = 'general-purpose'
        elif 'REVIEW_BUILTIN_SUBAGENT_TYPE' in obj_text:
            name = 'review-agent'
        else:
            nm = re.search(r'name:\s*[\'"]([^\'"]+)[\'"]', obj_text)
            if not nm:
                continue
            name = nm[1]

        desc_m = re.search(r'description:\s*\n?\s*(' + JS_STRING_RE.pattern + r')', obj_text)
        desc = decode_js_string(desc_m[1]) if desc_m else ''
        sp_m = re.search(r'systemPrompt:\s*\n?\s*(`(?:\\[\s\S]|[^`\\])*`|\'(?:\\.|[^\'])*\')', obj_text)
        prompt = decode_js_string(sp_m[1]) if sp_m else ''
        prompt = re.sub(
            r'\$\{(?:ToolNames|ToolDisplayNames)\.([A-Z0-9_]+)\}',
            lambda m: consts.get(m[1], m[0]),
            prompt,
        )
        tools_m = re.search(r'tools:\s*\[([\s\S]*?)\]', obj_text)
        tools: list[str] | str | None = None
        if tools_m:
            tools = [consts.get(m[1], m[1]) for m in re.finditer(r'ToolNames\.([A-Z0-9_]+)', tools_m[1])]
        exec_m = re.search(r"executor:\s*\{\s*kind:\s*'([^']+)',\s*command:\s*'([^']+)'", obj_text)
        extra: dict[str, object] = {}
        if exec_m:
            extra['executor_kind'] = exec_m[1]
            extra['executor_command'] = exec_m[2]
        color_m = re.search(r"color:\s*'([^']+)'", obj_text)
        if color_m:
            extra['color'] = color_m[1]
        specs.append(SubagentSpec(
            slug=slugify(name),
            name=name,
            harness='qwen-code',
            source_path=path,
            evidence_paths=[tool_names_path],
            description=desc,
            prompt_body=prompt,
            tools=tools if tools is not None else ('*' if name == 'general-purpose' else None),
            read_only=(name in {'Explore', 'review-agent'}),
            extra_config=extra,
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_grok(read_blob: Reader) -> list[dict]:
    task_path = 'crates/common/xai-tool-types/src/task.rs'
    tpl_path = 'crates/codegen/xai-grok-agent/templates/subagent_prompt.md'
    src_path = 'crates/codegen/xai-grok-agent/src/prompt/subagent_prompts.rs'
    task_src = read_utf8(read_blob, task_path)
    if not task_src:
        return []
    prompts: dict[str, str] = {}
    for pname in ('GENERAL_PURPOSE_PROMPT', 'EXPLORE_PROMPT', 'PLAN_PROMPT'):
        m = re.search(rf'pub const {pname}:\s*&str\s*=\s*"([\s\S]*?)";', task_src)
        if m:
            raw = m[1].replace('\\\n', '')
            prompts[pname] = raw.replace('\\"', '"').replace('\\n', '\n')
    specs: list[SubagentSpec] = []
    for m in re.finditer(r'pub const (\w+_SUBAGENT):\s*BuiltinSubagent\s*=\s*BuiltinSubagent\s*\{([\s\S]*?)\n\};', task_src):
        body = m[2]
        nm = re.search(r'name:\s*"([^"]+)"', body)
        dm = re.search(r'description:\s*"([^"]+)"', body)
        tm = re.search(r'tools_template:\s*"([\s\S]*?)",\s*\n\s*prompt_template:\s*(\w+)', body)
        if not (nm and tm):
            continue
        aname = nm[1]
        tools_note = tm[1].replace('\\\n', '').replace(r'\u{2014}', '—').strip()
        tools_kinds = re.findall(r'\$\{\{\s*(tools\.by_kind\.[a-z_]+)\s*\}\}', tools_note)
        specs.append(SubagentSpec(
            slug=slugify(aname),
            name=aname,
            harness='grok-build',
            source_path=task_path,
            evidence_paths=[tpl_path, src_path],
            description=dm[1] if dm else '',
            prompt_body=prompts.get(tm[2], ''),
            tools=tools_kinds or None,
            read_only=(aname in {'explore', 'plan'}),
            extra_config={'tools_template': tools_note},
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_mimo(read_blob: Reader) -> list[dict]:
    agent_path = 'packages/cli/src/agent/agent.ts'
    src = read_utf8(read_blob, agent_path)
    if not src:
        return []
    prompt_imports = dict(re.findall(r'import (PROMPT_\w+) from ["\']\./([^"\']+\.txt)["\']', src))
    specs: list[SubagentSpec] = []
    start = src.find('const agents: Record<string, Info> = {')
    if start < 0:
        return []
    brace = src.find('{', start + 20)
    bal = extract_balanced(src, brace, '{', '}')
    if not bal:
        return []
    block = bal[0]
    for m in re.finditer(r'(?m)^\s{10}(?:"([a-z0-9-]+)"|([a-z0-9-]+)):\s*\{', block):
        key_name = m[1] or m[2]
        entry_res = extract_balanced(block, m.end() - 1, '{', '}')
        if not entry_res:
            continue
        body = entry_res[0]
        mode_m = re.search(r'mode:\s*["\']([^"\']+)["\']', body)
        mode = mode_m[1] if mode_m else None
        if mode != 'subagent':
            continue
        desc_m = re.search(r'description:\s*(' + JS_STRING_RE.pattern + r')', body)
        desc = decode_js_string(desc_m[1]) if desc_m else ''
        prompt_m = re.search(r'prompt:\s*(PROMPT_\w+)', body)
        prompt_text = ''
        evidence = [agent_path]
        if prompt_m and prompt_m[1] in prompt_imports:
            ppath = 'packages/cli/src/agent/' + prompt_imports[prompt_m[1]]
            evidence.append(ppath)
            prompt_text = read_utf8(read_blob, ppath)
        elif key_name == 'checkpoint-writer':
            prompt_text = 'Fork subagent: freezes parent full LLM request prefix (`ForkContext`); no separate base prompt template.'
        allow_m = re.search(r'toolAllowlist:\s*\[([^\]]*)\]', body)
        tools: list[str] | str | None = '*'
        if allow_m:
            tools = [s.strip().strip('"\'') for s in allow_m[1].split(',') if s.strip()]
        else:
            allow_pairs = re.findall(r'([a-z_]+):\s*"allow"', body)
            if '"*": "deny"' in body or "'*': 'deny'" in body:
                tools = [t for t in allow_pairs if t != 'external_directory']
        model_m = re.search(r'modelRef:\s*["\']([^"\']+)["\']', body)
        specs.append(SubagentSpec(
            slug=slugify(key_name),
            name=key_name,
            harness='mimo-code',
            source_path=agent_path,
            evidence_paths=evidence,
            description=desc,
            prompt_body=prompt_text,
            tools=tools,
            mode=mode,
            model=model_m[1] if model_m else 'inherit',
            read_only=(key_name in {'explore', 'title', 'summary', 'compaction'}),
            extra_config={
                'hidden': ('hidden: true' in body) or None,
                'completionGate': ('completionGate: true' in body) or None,
            },
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_minimax(read_blob: Reader) -> list[dict]:
    index_path = 'packages/local-runtime-v2/assets/agents/builtin-agents.json'
    raw = read_utf8(read_blob, index_path)
    if not raw:
        return []
    import json
    names = json.loads(raw)
    specs: list[SubagentSpec] = []
    base = 'packages/local-runtime-v2/assets/agents/'
    for name in names:
        agent_md_path = f'{base}{name}/agent.md'
        sp_path = f'{base}{name}/system-prompt.md.hbs'
        persona_en = f'{base}{name}/PERSONA.md'
        persona_zh = f'{base}{name}/PERSONA-zh.md'
        meta: dict[str, object] = {}
        evidence = [index_path]
        if am := read_utf8(read_blob, agent_md_path):
            evidence.append(agent_md_path)
            meta, _ = parse_frontmatter(am)
        parts: list[str] = []
        if pe := read_utf8(read_blob, persona_en):
            evidence.append(persona_en)
            parts.append('### Persona (EN)\n\n' + pe.strip())
        if pz := read_utf8(read_blob, persona_zh):
            evidence.append(persona_zh)
            parts.append('### Persona (ZH)\n\n' + pz.strip())
        if sp := read_utf8(read_blob, sp_path):
            evidence.append(sp_path)
            parts.append(sp.strip())
        if not parts:
            continue
        tools = meta.get('tools')
        specs.append(SubagentSpec(
            slug=slugify(name),
            name=name,
            harness='minimax-code',
            source_path=sp_path if sp_path in evidence else persona_en,
            evidence_paths=evidence,
            description=f'MiniMax built-in `{name}` agent registered in `builtin-agents.json`.',
            prompt_body='\n\n'.join(parts),
            tools=_split_csv_or_list(tools),
            mode=('primary' if name == 'mavis' else 'subagent'),
            read_only=(name in {'explore', 'verifier'}),
            extra_config={k: v for k, v in meta.items() if k != 'tools'},
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_step(read_blob: Reader, paths: list[str]) -> list[dict]:
    src_path = 'packages/coding-agent/src/features/step-subagent-agents.ts'
    src = read_utf8(read_blob, src_path)
    specs: list[SubagentSpec] = []
    if src:
        start = src.find('const BUILTIN_AGENTS')
        eq = src.find('=', start) if start >= 0 else -1
        bracket = src.find('[', eq) if eq >= 0 else -1
        bal = extract_balanced(src, bracket, '[', ']') if bracket >= 0 else None
        if bal:
            idx = 0
            block = bal[0][1:-1]
            while idx < len(block):
                brace = block.find('{', idx)
                if brace < 0:
                    break
                obj = extract_balanced(block, brace, '{', '}')
                if not obj:
                    break
                body, idx = obj
                nm = re.search(r'name:\s*"([^"]+)"', body)
                dm = re.search(r'description:\s*"([^"]+)"', body)
                pm = re.search(r'systemPrompt:\s*(?:`\s*|")([\s\S]*?)(?:`|",)', body)
                tm = re.search(r'tools:\s*(\[[^\]]+\]|undefined)', body)
                if not nm:
                    continue
                tools: list[str] | str | None = '*'
                if tm and tm[1] != 'undefined':
                    tools = [s.strip().strip('"\'') for s in tm[1][1:-1].split(',') if s.strip()]
                specs.append(SubagentSpec(
                    slug=slugify(nm[1]),
                    name=nm[1],
                    harness='step-code',
                    source_path=src_path,
                    description=dm[1] if dm else '',
                    prompt_body=pm[1].strip() if pm else '',
                    tools=tools,
                    mode='builtin',
                    read_only=(nm[1] != 'general'),
                ))
    # Also migrate example subagent definitions shipped in Step Code examples.
    for path in sorted(paths):
        if re.fullmatch(r'packages/coding-agent/examples/extensions/subagent/agents/[^/]+\.md', path):
            content = read_utf8(read_blob, path)
            meta, body = parse_frontmatter(content)
            name = str(meta.get('name') or PurePosixPath(path).stem)
            specs.append(SubagentSpec(
                slug=f'example-{slugify(name)}',
                name=f'{name} (example)',
                harness='step-code',
                source_path=path,
                description=str(meta.get('description', 'Extension example subagent shipped with Step Code.')),
                prompt_body=body,
                tools=_split_csv_or_list(meta.get('tools')),
                model=str(meta['model']) if meta.get('model') else None,
                mode='extension-example',
            ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def _extract_deepseek(read_blob: Reader) -> list[dict]:
    child = 'packages/subagent/subagent/src/child-agent.ts'
    tool_sub = 'packages/subagent/tool-subagent/src/index.ts'
    structured = 'packages/subagent/subagent/src/structured.ts'
    child_src = read_utf8(read_blob, child)
    tool_src = read_utf8(read_blob, tool_sub)
    struct_src = read_utf8(read_blob, structured)
    if not (child_src and tool_src):
        return []
    prompt_notes = [
        'DeepSeek Harness delegates subagents via `tool-subagent` and `ctx.subagents` providers (`spawn`, `acp`).',
        'Each child inherits or restricts tools via `ToolRestriction`, carries `PERSONA_PREFIX_SECTION`, and tracks `delegationDepth` against `maxDepth`.',
    ]
    if struct_src:
        prompt_notes.append('Structured subagent outputs are enforced via `structured_output` JSON Schema validation (`structured.ts`).')
    spec = SubagentSpec(
        slug='delegated-child-runtime',
        name='subagent',
        harness='deepseek-harness',
        source_path=child,
        evidence_paths=[tool_sub, structured] if struct_src else [tool_sub],
        description='Dynamic Cordis preset / scoped subagent runtime (`ctx.subagents` providers such as `spawn` and `acp`).',
        prompt_body='\n\n'.join(prompt_notes),
        tools='configurable via preset / ToolRestriction',
        extra_config={'default_max_depth': 1, 'providers': ['spawn', 'acp']},
    )
    return _render_subagent_pair(spec)


def _extract_leaks(read_blob: Reader, paths: list[str]) -> list[dict]:
    records: list[dict] = []
    for path in sorted(paths):
        if path.startswith('Anthropic/claude-code/agents/') and path.endswith('.md'):
            target = ('Anthropic', 'claude-code')
            harness = 'claude-code'
        elif path.startswith('GLM/agents/') and path.endswith('.md'):
            target = ('Z.ai', 'glm-leaks')
            harness = 'glm-leaks'
        else:
            continue
        content = read_utf8(read_blob, path)
        if not content.strip():
            continue
        meta, body = parse_frontmatter(content)
        raw_name = str(meta.get('name') or PurePosixPath(path).stem.removeprefix('subagent-'))
        desc_parts = [str(meta.get('whenToUse') or meta.get('description') or '')]
        if meta.get('whenToUseLean'):
            desc_parts.append(f"**Lean Trigger (`whenToUseLean`):** {meta['whenToUseLean']}")
        disallowed = _split_csv_or_list(meta.get('disallowedTools'))
        tools = _split_csv_or_list(meta.get('tools'))
        extra = {
            k: v for k, v in meta.items()
            if k not in {'name', 'whenToUse', 'whenToUseLean', 'description', 'tools', 'disallowedTools', 'model'}
        }
        spec = SubagentSpec(
            slug=slugify(raw_name),
            name=raw_name,
            harness=harness,
            source_path=path,
            description='\n\n'.join(p for p in desc_parts if p),
            prompt_body=body,
            tools=tools,
            disallowed_tools=disallowed if isinstance(disallowed, list) else None,
            model=str(meta['model']) if meta.get('model') is not None else None,
            read_only=('Edit' in (disallowed or []) or raw_name.lower() in {'explore', 'plan'}),
            extra_config=extra,
            target=target,
        )
        records.extend(_render_subagent_pair(spec))
    return records


def _extract_mistral_vibe(read_blob: Reader) -> list[dict]:
    """Extract the built-in Vibe agent profiles from their Python definitions."""
    models_path = 'vibe/core/agents/models.py'
    enums_path = 'vibe/agents.py'
    source = read_utf8(read_blob, models_path)
    if not source:
        return []
    enum_source = read_utf8(read_blob, enums_path)

    enum_values: dict[str, str] = {}
    for enum_name in ('BuiltinAgentName', 'AgentType', 'AgentSafety'):
        enum_values.update(_vibe_enum_values(source, enum_name))
    enum_values.update(_vibe_enum_values(enum_source, 'AgentType'))
    enum_values.update(_vibe_enum_values(enum_source, 'AgentSafety'))

    assignments = pystatic.module_assignments(source)
    builtin = assignments.get('BUILTIN_AGENTS')
    entries: list[tuple[str, str]] = []
    if isinstance(builtin, ast.Dict):
        for key, value in zip(builtin.keys, builtin.values):
            if isinstance(key, ast.Attribute) and isinstance(value, ast.Name):
                member = key.attr
                entries.append((enum_values.get(member, member.lower()), value.id))

    specs: list[SubagentSpec] = []
    for agent_slug, variable in entries:
        node = assignments.get(variable)
        if not isinstance(node, ast.Call) or ast.unparse(node.func) != 'AgentProfile':
            continue
        keywords = {kw.arg: kw.value for kw in node.keywords if kw.arg}
        positional = list(node.args)

        def pick(index: int, keyword: str) -> ast.AST | None:
            if len(positional) > index:
                return positional[index]
            return keywords.get(keyword)

        name_node = pick(0, 'name')
        display_node = pick(1, 'display_name')
        description_node = pick(2, 'description')
        safety_node = pick(3, 'safety')
        type_node = pick(4, 'agent_type')
        overrides_node = pick(5, 'overrides')

        if name_node is None:
            continue
        name = _vibe_resolve_ref(ast.unparse(name_node), enum_values)
        display_name = (
            pystatic.literal_text(display_node) if display_node is not None else name
        )
        description = pystatic.literal_text(description_node) if description_node is not None else ''
        safety = _vibe_resolve_ref(ast.unparse(safety_node), enum_values) if safety_node is not None else ''
        agent_type = _vibe_resolve_ref(ast.unparse(type_node), enum_values) if type_node is not None else 'agent'

        overrides: dict[str, object] = {}
        if overrides_node is not None:
            try:
                loaded = ast.literal_eval(overrides_node)
            except (ValueError, SyntaxError):
                loaded = None
            if isinstance(loaded, dict):
                overrides = loaded

        prompt_id = overrides.get('system_prompt_id')
        prompt_body = ''
        prompt_path = ''
        if isinstance(prompt_id, str):
            candidate = f'vibe/core/prompts/{prompt_id}.md'
            body = read_utf8(read_blob, candidate)
            if body.strip():
                prompt_body = body.strip()
                prompt_path = candidate

        enabled_tools = overrides.get('enabled_tools')
        tools = [str(item) for item in enabled_tools] if isinstance(enabled_tools, list) else None

        notes = [
            f'- 内置 agent profile 名称：`{name}`；安全等级：`{safety}`；类型：`{agent_type}`。',
            '- 内置 profile 定义在 `vibe/core/agents/models.py`，由 `vibe/core/agents/registry.py` 负责发现与覆盖。',
        ]
        if prompt_path:
            notes.append(f'- 该 profile 的系统提示词由 `system_prompt_id: "{prompt_id}"` 指向 `{prompt_path}`。')
        if agent_type == 'subagent':
            notes.append('- 子代理由 `task` 工具派生，默认允许的子代理为 `explore`（`TaskToolConfig.allowlist`）。')

        specs.append(SubagentSpec(
            slug=slugify(agent_slug),
            name=display_name or agent_slug,
            harness='mistral-vibe',
            source_path=models_path,
            description=description.strip(),
            prompt_body=prompt_body,
            evidence_paths=[path for path in (prompt_path, enums_path) if path],
            tools=tools,
            read_only=(agent_type == 'subagent'),
            mode=f'builtin-{agent_type}',
            extra_config={'agent': agent_slug, 'safety': safety},
            notes=notes,
        ))
    return [rec for s in specs for rec in _render_subagent_pair(s)]


def extract_subagents(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Extract built-in subagent prompt and tool-config pairs across supported harnesses."""
    handlers = {
        'codex': lambda: _extract_codex(read_blob),
        'zcode': lambda: _extract_zcode(read_blob),
        'gemini-cli': lambda: _extract_gemini(read_blob),
        'kimi-code': lambda: _extract_kimi(read_blob),
        'qwen-code': lambda: _extract_qwen(read_blob),
        'deepseek-harness': lambda: _extract_deepseek(read_blob),
        'grok-build': lambda: _extract_grok(read_blob),
        'mimo-code': lambda: _extract_mimo(read_blob),
        'minimax-code': lambda: _extract_minimax(read_blob),
        'step-code': lambda: _extract_step(read_blob, paths),
        'system-prompts-leaks': lambda: _extract_leaks(read_blob, paths),
        'mistral-vibe': lambda: _extract_mistral_vibe(read_blob),
    }
    fn = handlers.get(source_id)
    return fn() if fn else []
