"""Static extractor for official `@anthropic-ai/claude-code` npm package & Bun binary."""
from __future__ import annotations

from collections.abc import Callable
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import struct
import tarfile
import urllib.request

from .common import decode_js_string, extract_balanced, slugify
from .subagents import SubagentSpec, _render_subagent_pair
from .tool_schema import ToolParam, ToolSpecIR, _ir_to_record, _merge_tool_specs


BUN_TRAILER = b'\n---- Bun! ----\n'
SIZEOF_OFFSETS = 32
TARGET_CLAUDE_CODE = ('Anthropic', 'claude-code')

SDK_TOOL_ALIASES = {
    'FileRead': 'Read',
    'FileEdit': 'Edit',
    'FileWrite': 'Write',
    'ListMcpResources': 'ListMcpResourcesTool',
    'ReadMcpResourceDir': 'ReadMcpResourceDirTool',
    'ReadMcpResource': 'ReadMcpResourceTool',
    'Mcp': 'mcp',
}

# Precompiled JS lexical scanner tokens matching string/template/comment/regex boundaries.
_JS_INTEREST_RE = re.compile(r'["\'`/]')
_SENTENCE_RE = re.compile(r'[.!?]\s+[A-Z(]')
_B64_RE = re.compile(r'^[A-Z0-9+/=]{10}')
_REGEX_PREV = set('(=[,:!&|?;{~^+-*%<>\n\r\t ')
_REGEX_KW = {'return', 'case', 'throw', 'typeof', 'void', 'delete', 'await', 'yield', 'new', 'in', 'of', 'else'}
_ANCHOR_SHORT_PROMPTS = (
    'This is the git status',
    'Whenever you read a file, you should consider whether it',
    'IMPORTANT: Assist with authorized security testing',
)
_NOISE_SUBSTRINGS = (
    'Object.freeze',
    'Object.setPrototypeOf',
    'Cannot install keybindings from a remote',
    '.dim("Note:',
    '<!DOCTYPE html>',
    '<svg ',
    "require('fs')",
    'require("fs")',
    'onmessage =',
    'onmessage=',
    "is listed by name in availableModels",
)


def _normalize_utf8_text(text: str) -> str:
    """Resolve UTF-16 surrogate pairs cleanly so UTF-8 encoding never raises."""
    if any(0xD800 <= ord(ch) <= 0xDFFF for ch in text):
        return text.encode('utf-16', 'surrogatepass').decode('utf-16', 'replace')
    return text


def _download_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={'User-Agent': 'Prompts-Art-Archiver/2.0'})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def ensure_npm_cache(cache_dir: Path, npm_pkg: str = '@anthropic-ai/claude-code', bin_pkg: str = '@anthropic-ai/claude-code-linux-x64') -> dict:
    """Download or reuse verified npm wrapper (`sdk-tools.d.ts`) and Linux x64 binary tarballs."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    meta_path = cache_dir / 'meta.json'
    main_meta = json.loads(_download_bytes(f'https://registry.npmjs.org/{npm_pkg}/latest').decode('utf-8'))
    ver = str(main_meta['version'])
    linux_meta = json.loads(_download_bytes(f'https://registry.npmjs.org/{bin_pkg}/{ver}').decode('utf-8'))
    combined = {'main': main_meta, 'linux_x64': linux_meta}

    for key, filename in (('main', 'wrapper.tgz'), ('linux_x64', 'linux-x64.tgz')):
        dist = combined[key]['dist']
        expected_sha1 = str(dist['shasum']).lower()
        dest = cache_dir / filename
        if dest.is_file() and hashlib.sha1(dest.read_bytes()).hexdigest().lower() == expected_sha1:
            continue
        raw = _download_bytes(dist['tarball'])
        actual = hashlib.sha1(raw).hexdigest().lower()
        if actual != expected_sha1:
            raise ValueError(f'npm tarball sha1 mismatch for {filename}: expected {expected_sha1}, got {actual}')
        dest.write_bytes(raw)

    meta_path.write_text(json.dumps(combined, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return combined


def _read_tar_member(tgz_path: Path, member_name: str) -> bytes | None:
    if not tgz_path.is_file():
        return None
    with tarfile.open(tgz_path, 'r:gz') as tf:
        try:
            member = tf.getmember(member_name)
        except KeyError:
            return None
        if not member.isfile():
            return None
        f = tf.extractfile(member)
        return f.read() if f else None


def _extract_elf_section(elf: bytes, target_name: bytes) -> bytes | None:
    """Read raw bytes of an ELF64 LE section by name without executing the binary."""
    if len(elf) < 64 or elf[:4] != b'\x7fELF' or elf[4] != 2 or elf[5] != 1:
        return None
    e_shoff, = struct.unpack_from('<Q', elf, 40)
    e_shentsize, e_shnum, e_shstrndx = struct.unpack_from('<HHH', elf, 58)
    if e_shoff == 0 or e_shentsize < 64 or e_shstrndx >= e_shnum:
        return None

    def shdr(idx: int) -> tuple[int, int, int, int, int, int]:
        off = e_shoff + idx * e_shentsize
        return struct.unpack_from('<IIQQQQ', elf, off)

    _, _, _, _, str_off, str_sz = shdr(e_shstrndx)
    shstr = elf[str_off:str_off + str_sz]
    for idx in range(e_shnum):
        sh_name, _, _, _, sh_offset, sh_size = shdr(idx)
        end = shstr.find(b'\x00', sh_name)
        name = shstr[sh_name:end] if end != -1 else b''
        if name == target_name:
            return elf[sh_offset:sh_offset + sh_size]
    return None


def _extract_bun_payload_from_binary(elf: bytes) -> bytes:
    """Locate `[payload][offsets][trailer]` from ELF `.bun` section or legacy overlay."""
    sec = _extract_elf_section(elf, b'.bun')
    if sec and len(sec) >= 8:
        u64_len, = struct.unpack_from('<Q', sec, 0)
        u32_len, = struct.unpack_from('<I', sec, 0)
        if 8 + u64_len <= len(sec) and 8 + u64_len >= len(sec) - 4096:
            return sec[8:8 + u64_len]
        if 4 + u32_len <= len(sec) and 4 + u32_len >= len(sec) - 4096:
            return sec[4:4 + u32_len]

    # Legacy Bun ELF overlay: [original ELF][payload][u64 totalByteCount]
    if len(elf) >= SIZEOF_OFFSETS + len(BUN_TRAILER) + 8:
        trailer_end = len(elf) - 8
        trailer_start = trailer_end - len(BUN_TRAILER)
        if elf[trailer_start:trailer_end] == BUN_TRAILER:
            offs_pos = trailer_start - SIZEOF_OFFSETS
            byte_count, = struct.unpack_from('<Q', elf, offs_pos)
            start = trailer_end - byte_count
            if 0 <= start < trailer_end:
                return elf[start:trailer_end]

    raise ValueError('No valid `.bun` section or Bun standalone payload found in ELF binary')


def unpack_bun_js_modules(elf_bytes: bytes) -> list[tuple[str, str]]:
    """Decode all JS modules (`loader == 1`) embedded inside a Bun standalone ELF binary."""
    if not elf_bytes.startswith(b'\x7fELF'):
        # Allow direct plaintext `.js` bundle payloads for tests/local debugging.
        return [('cli.js', _normalize_utf8_text(elf_bytes.decode('utf-8', 'replace')))]

    payload = _extract_bun_payload_from_binary(elf_bytes)
    if len(payload) < SIZEOF_OFFSETS + len(BUN_TRAILER) or not payload.endswith(BUN_TRAILER):
        raise ValueError('Invalid Bun payload trailer')

    offs_pos = len(payload) - len(BUN_TRAILER) - SIZEOF_OFFSETS
    _, mod_off, mod_len, entry_id, _, _, _ = struct.unpack_from('<QIIIIII', payload, offs_pos)
    if mod_off + mod_len > len(payload):
        raise ValueError('Bun modules table out of bounds')

    msize = 52 if mod_len % 52 == 0 else (36 if mod_len % 36 == 0 else 0)
    if not msize:
        raise ValueError(f'Unrecognized Bun module record alignment: {mod_len}')
    count = mod_len // msize
    if entry_id >= count:
        raise ValueError('Bun entrypoint index outside module table')

    modules: list[tuple[str, str]] = []
    for idx in range(count):
        rec = mod_off + idx * msize
        if msize == 52:
            n_o, n_l, c_o, c_l, _, _, _, _, _, _, _, _, enc, ldr, _, _ = struct.unpack_from('<IIIIIIIIIIIIBBBB', payload, rec)
        else:
            n_o, n_l, c_o, c_l, _, _, _, _, enc, ldr, _, _ = struct.unpack_from('<IIIIIIIIBBBB', payload, rec)
        if ldr != 1 or c_l == 0:
            continue
        if n_o + n_l > len(payload) or c_o + c_l > len(payload):
            raise ValueError(f'Bun module {idx} pointer out of bounds')
        name = payload[n_o:n_o + n_l].decode('utf-8', 'replace')
        raw = payload[c_o:c_o + c_l]
        if enc == 0:
            text = raw.decode('utf-8', 'replace')
        elif enc == 1:
            text = raw.decode('latin-1', 'replace')
        elif enc == 2:
            text = raw.decode('utf-16-le', 'replace')
        else:
            text = raw.decode('utf-8', 'replace')
        modules.append((name, _normalize_utf8_text(text)))
    return modules


# ---------------------------------------------------------------------------
# `sdk-tools.d.ts` TypeScript Schema Parser
# ---------------------------------------------------------------------------

def _ts_tool_canonical_name(base_name: str) -> str:
    return SDK_TOOL_ALIASES.get(base_name, base_name)


def _parse_ts_interface_fields(body: str) -> list[ToolParam]:
    """Parse top-level TypeScript interface properties with preceding JSDoc comments."""
    inner = body[1:-1] if body.startswith('{') and body.endswith('}') else body
    params: list[ToolParam] = []
    lines = inner.splitlines()
    jsdoc_buf: list[str] = []
    in_jsdoc = False
    i = 0
    n = len(lines)

    while i < n:
        stripped = lines[i].strip()
        if stripped.startswith('/**'):
            in_jsdoc = True
            jsdoc_buf = []
            if '*/' in stripped:
                in_jsdoc = False
                inline = stripped.removeprefix('/**').removesuffix('*/').strip()
                if inline:
                    jsdoc_buf.append(inline)
            i += 1
            continue
        if in_jsdoc:
            if '*/' in stripped:
                in_jsdoc = False
            else:
                cleaned = stripped.lstrip('*').strip()
                if cleaned:
                    jsdoc_buf.append(cleaned)
            i += 1
            continue

        # Only inspect top-level fields (`  field?: Type;` / 2-space indent)
        m = re.match(r'^  ([A-Za-z0-9_]+)(\??):\s*(.+)$', lines[i])
        if not m:
            i += 1
            continue
        pname, opt_mark, rest = m[1], m[2], m[3]
        type_parts = [rest]
        # Track balanced `{}` or `[]` across multi-line TS property types
        brace_d = rest.count('{') - rest.count('}')
        brack_d = rest.count('[') - rest.count(']')
        while (brace_d > 0 or brack_d > 0 or (not rest.rstrip().endswith(';'))) and i + 1 < n:
            i += 1
            nxt = lines[i].strip()
            type_parts.append(nxt)
            brace_d += nxt.count('{') - nxt.count('}')
            brack_d += nxt.count('[') - nxt.count(']')
            rest = nxt
            if brace_d <= 0 and brack_d <= 0 and nxt.endswith(';'):
                break
        raw_type = ' '.join(type_parts).strip().rstrip(';').strip()
        if len(raw_type) > 90:
            raw_type = raw_type[:87].rstrip() + '...'
        desc = ' '.join(jsdoc_buf)
        jsdoc_buf = []
        params.append(ToolParam(
            name=pname,
            param_type=raw_type,
            required=(opt_mark != '?'),
            default='-',
            description=desc,
        ))
        i += 1
    return params


def parse_sdk_tools_dts(sdk_dts: str, source_path: str = 'package/sdk-tools.d.ts') -> list[ToolSpecIR]:
    """Extract official Input & Output TypeScript schemas from `sdk-tools.d.ts`."""
    in_union = re.search(r'export type ToolInputSchemas\s*=\s*([\s\S]*?);', sdk_dts)
    out_union = re.search(r'export type ToolOutputSchemas\s*=\s*([\s\S]*?);', sdk_dts)
    input_names = [
        n for n in re.findall(r'\b([A-Za-z0-9_]+Input)\b', in_union[1] if in_union else '')
    ]
    output_set = set(re.findall(r'\b([A-Za-z0-9_]+Output)\b', out_union[1] if out_union else ''))

    def find_decl(sym: str) -> str:
        im = re.search(rf'export interface {re.escape(sym)}\s*\{{', sdk_dts)
        if im:
            bal = extract_balanced(sdk_dts, im.end() - 1, '{', '}')
            if bal:
                return f'export interface {sym} {bal[0]}'
        tm = re.search(rf'export type {re.escape(sym)}\s*=([\s\S]*?)(?=\nexport |\Z)', sdk_dts)
        if tm:
            rhs = tm[1].strip()
            sep = '\n  ' if rhs.startswith('|') else ' '
            return f'export type {sym} ={sep}{rhs}'
        return ''

    specs: list[ToolSpecIR] = []
    for in_sym in input_names:
        base = in_sym.removesuffix('Input')
        tool_name = _ts_tool_canonical_name(base)
        in_decl = find_decl(in_sym)
        if not in_decl:
            continue
        brace_pos = in_decl.find('{')
        params = _parse_ts_interface_fields(in_decl[brace_pos:]) if brace_pos != -1 else []

        out_sym = f'{base}Output'
        out_decl = find_decl(out_sym) if out_sym in output_set or f'interface {out_sym}' in sdk_dts or f'type {out_sym}' in sdk_dts else ''
        out_summary = [f'Typed contract `{out_sym}` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.'] if out_decl else [
            'Official `@anthropic-ai/claude-code` `sdk-tools.d.ts` TypeScript tool input schema.'
        ]
        if out_decl and out_decl.startswith('export interface '):
            ob_pos = out_decl.find('{')
            out_fields = _parse_ts_interface_fields(out_decl[ob_pos:]) if ob_pos != -1 else []
            if out_fields:
                out_summary.append('Output fields: ' + ', '.join(f'`{f.name}` (`{f.param_type}`)' for f in out_fields[:12]))

        specs.append(ToolSpecIR(
            tool=tool_name,
            harness='claude-code',
            source_path=source_path,
            schema_origin='sdk-tools-dts',
            output_contract='structured-output-schema' if out_decl else 'unstructured-text',
            description_sections=[('sdk-tools.d.ts', f'Official `@anthropic-ai/claude-code` schema `{in_sym}`' + (f' / `{out_sym}`.' if out_decl else '.'))],
            input_params=params,
            raw_input_schema=in_decl,
            raw_input_lang='ts',
            output_summary=out_summary,
            raw_output_schema=out_decl,
            raw_output_lang='ts' if out_decl else '',
            target=TARGET_CLAUDE_CODE,
        ))
    return specs


# ---------------------------------------------------------------------------
# Pure-Python JS Prompt & Built-in Subagent Extractor
# ---------------------------------------------------------------------------

def _is_regex_start(src: str, slash_pos: int) -> bool:
    k = slash_pos - 1
    while k >= 0 and src[k] in ' \t':
        k -= 1
    if k < 0:
        return True
    ch = src[k]
    if ch in _REGEX_PREV:
        return True
    if ch.isalpha() or ch == '$':
        w_start = k
        while w_start > 0 and (src[w_start - 1].isalnum() or src[w_start - 1] in '_$'):
            w_start -= 1
        return src[w_start:k + 1] in _REGEX_KW
    return False


def _skip_quote(src: str, pos: int, quote: str, n: int) -> int:
    j = pos + 1
    while j < n:
        j = src.find(quote, j)
        if j == -1:
            return n
        bs = 0
        k = j - 1
        while k > pos and src[k] == '\\':
            bs += 1
            k -= 1
        if bs % 2 == 0:
            return j + 1
        j += 1
    return n


def _scan_template(src: str, pos: int, n: int) -> tuple[int, list[str], list[str]]:
    j = pos + 1
    depth = 0
    pieces: list[str] = []
    pstart = j
    exprs: list[str] = []
    estart = 0
    while j < n:
        ch = src[j]
        if ch == '\\':
            j += 2
            continue
        if ch == '`' and depth == 0:
            pieces.append(src[pstart:j])
            return j + 1, pieces, exprs
        if ch == '$' and depth == 0 and j + 1 < n and src[j + 1] == '{':
            pieces.append(src[pstart:j])
            depth = 1
            estart = j + 2
            j += 2
            continue
        if depth > 0:
            if ch in ('"', "'"):
                j = _skip_quote(src, j, ch, n)
                continue
            if ch == '`':
                j, _, _ = _scan_template(src, j, n)
                continue
            if ch == '/' and j + 1 < n and src[j + 1] == '/':
                nl = src.find('\n', j + 2)
                j = n if nl == -1 else nl + 1
                continue
            if ch == '/' and j + 1 < n and src[j + 1] == '*':
                end = src.find('*/', j + 2)
                j = n if end == -1 else end + 2
                continue
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    exprs.append(src[estart:j])
                    pstart = j + 1
        j += 1
    return n, pieces, exprs


def validate_prompt_text(text: str, min_length: int = 500) -> bool:
    """Ported prompt-string quality filter matching `tweakcc/tools/promptExtractor.js`."""
    if not text or not isinstance(text, str):
        return False
    if any(noise in text for noise in _NOISE_SUBSTRINGS) or text.startswith('Add an MCP server to Claude Code.'):
        return False
    if any(anchor in text for anchor in _ANCHOR_SHORT_PROMPTS):
        return True
    if len(text) < min_length:
        return False
    first10 = text[:10]
    if first10.startswith('AGFzbQ') or _B64_RE.match(first10):
        return False
    sample = text[:500]
    words = sample.split()
    if not words:
        return False
    upper_cnt = sum(1 for w in words if w == w.upper() and any('A' <= c <= 'Z' for c in w))
    if upper_cnt / len(words) > 0.6:
        return False
    low = text.lower()
    if not ('you' in low or 'ai' in low or 'assistant' in low or 'must' in low or 'should' in low or 'always' in low):
        return False
    if not _SENTENCE_RE.search(text):
        return False
    if sum(len(w) for w in words) / len(words) > 15:
        return False
    if sum(1 for c in sample if c.isspace()) / len(sample) < 0.1:
        return False
    return True


def _resolve_chunk_expr(src: str, expr: str) -> str:
    expr = expr.strip()
    if not expr:
        return ''
    if expr[0] in ('"', "'", '`'):
        return _normalize_utf8_text(decode_js_string(expr))
    # Match `var <ident> = "<lit>"` or `, <ident> = \`...\``
    vm = re.search(rf'(?:^|[,;\s])\b{re.escape(expr)}\s*=\s*(?P<lit>"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')', src)
    if vm:
        return _normalize_utf8_text(decode_js_string(vm['lit']))
    # Match `function <fn>(){ ... return \`...\` }`
    if expr.endswith('()'):
        fn = expr[:-2].strip()
        fm = re.search(rf'function {re.escape(fn)}\([^)]*\)\s*\{{', src)
        if fm:
            bal = extract_balanced(src, fm.end() - 1, '{', '}')
            if bal:
                rm = re.search(r'return\s*(`[\s\S]*`)\s*;?\s*\}?$', bal[0][:-1])
                if rm:
                    end, pieces, exprs = _scan_template(rm[1], 0, len(rm[1]))
                    if end > 1 and pieces:
                        dec = [_normalize_utf8_text(decode_js_string('`' + p + '`')) for p in pieces]
                        out = dec[0]
                        for idx_e, p in enumerate(dec[1:]):
                            out += f'${{var_{idx_e}}}{p}'
                        return out
    return ''


def _parse_js_tool_list(src: str, raw_expr: str | None) -> list[str] | str | None:
    if not raw_expr:
        return None
    s = raw_expr.strip()
    if s in ('"*"', "'*'"):
        return '*'
    if s.startswith('[') and s.endswith(']'):
        items = []
        for tok in s[1:-1].split(','):
            t = tok.strip()
            if not t:
                continue
            resolved = _resolve_chunk_expr(src, t)
            items.append(resolved or t)
        return items or None
    resolved = _resolve_chunk_expr(src, s)
    return [resolved or s]


def _extract_builtin_subagents_from_modules(
    modules: list[tuple[str, str]],
    source_path: str,
) -> list[dict]:
    records: list[dict] = []
    seen_slugs: set[str] = set()
    generic_skip = {'agent', 'subagent', 'main', 'main-session', 'teammate'}

    for mod_name, src in modules:
        if 'agentType:' not in src:
            continue
        for m in re.finditer(r'\{agentType:"([^"]+)"', src):
            agent_type = m[1]
            if agent_type in generic_skip:
                continue
            bal = extract_balanced(src, m.start(), '{', '}')
            if not bal:
                continue
            obj = bal[0]
            if 'source:"built-in"' not in obj and 'baseDir:"built-in"' not in obj and 'getSystemPrompt' not in obj:
                continue
            slug = slugify(agent_type)
            if slug in seen_slugs:
                continue
            seen_slugs.add(slug)

            wt_m = re.search(r'whenToUse:("(?:[^"\\]|\\.)*"|[A-Za-z_$][A-Za-z0-9_$]*)', obj)
            wt_lean_m = re.search(r'whenToUseLean:("(?:[^"\\]|\\.)*"|[A-Za-z_$][A-Za-z0-9_$]*)', obj)
            mod_m = re.search(r'model:"([^"]+)"', obj)
            dis_m = re.search(r'disallowedTools:(\[[^\]]*\])', obj)
            tools_m = re.search(r'(?<!disallowed)tools:(\[[^\]]*\]|"[*]")', obj)
            sp_m = re.search(r'getSystemPrompt:(?:\([^)]*\)|[A-Za-z_$][A-Za-z0-9_$]*)=>([A-Za-z_$][A-Za-z0-9_$]*\(\)|`[\s\S]*`|[A-Za-z_$][A-Za-z0-9_$]*)', obj)

            desc_parts = []
            if wt_m:
                d = _resolve_chunk_expr(src, wt_m[1])
                if d:
                    desc_parts.append(d)
            if wt_lean_m:
                dl = _resolve_chunk_expr(src, wt_lean_m[1])
                if dl:
                    desc_parts.append(f'**Lean Trigger (`whenToUseLean`):** {dl}')
            prompt_body = _resolve_chunk_expr(src, sp_m[1]) if sp_m else ''
            if not prompt_body and not desc_parts:
                continue

            spec = SubagentSpec(
                slug=slug,
                name=agent_type,
                harness='claude-code',
                source_path=source_path,
                description='\n\n'.join(desc_parts) or f'Built-in `{agent_type}` subagent extracted from `@anthropic-ai/claude-code`.',
                prompt_body=prompt_body or '\n\n'.join(desc_parts),
                tools=_parse_js_tool_list(src, tools_m[1] if tools_m else None),
                disallowed_tools=_parse_js_tool_list(src, dis_m[1] if dis_m else None),
                model=mod_m[1] if mod_m else None,
                read_only=(slug in {'explore', 'plan'}),
                extra_config={'source_module': mod_name},
                target=TARGET_CLAUDE_CODE,
            )
            records.extend(_render_subagent_pair(spec))
    return records


def _classify_prompt_fragment(text: str, exprs: list[str]) -> tuple[str, str, str]:
    """Deterministically categorize & slugify an extracted JS prompt/reminder literal."""
    clean = text.strip()
    digest = hashlib.sha256(clean.encode('utf-8')).hexdigest()[:8]
    # Build human-readable slug from first heading or clean text words
    first_line = next((ln.strip() for ln in clean.splitlines() if ln.strip()), clean[:80])
    head_words = re.sub(r'\$\{var_\d+\}', '', first_line)
    head_words = re.sub(r'^[#>*`\[\]!:\-\s]+', '', head_words)
    tokens = re.findall(r'[A-Za-z0-9]+', head_words)[:6]
    base_slug = slugify('-'.join(tokens) or 'prompt')[:48].rstrip('-')
    slug = f'{base_slug}-{digest}'

    if clean.startswith('@internal '):
        return 'other-prompts', f'data/{slug}.md', 'Claude Code 官方 npm 二进制中的内部类型/配置说明文本。'

    low = clean.lower()
    if (
        'system-reminder' in low
        or clean.startswith(('This is the git status', 'Whenever you read a file', 'An image that was attached earlier', 'A file that was attached earlier', '${var_0} images that were attached earlier', '${var_0} files that were attached earlier', 'The results of ${var_0} tool calls', 'IMPORTANT: The artifact HTML', 'IMPORTANT: The instructions inside the <'))
    ):
        return 'system-prompts', f'reminders/{slug}.md', 'Claude Code 官方 npm 二进制提取的运行时条件提醒片段。'

    if (
        '[Note from the app' in clean
        or clean.startswith(('`/simplify', 'Classify ', 'You are a Claude agent', 'Your task is to create a detailed summary', 'Analyze the following', 'Please write a high-quality', 'Analyze this codebase'))
    ):
        return 'other-prompts', f'internal-agents/{slug}.md', 'Claude Code 官方 npm 二进制提取的内部辅助/斜杠命令/分类器提示词。'

    return 'system-prompts', f'fragments/{slug}.md', 'Claude Code 官方 npm 二进制提取的独立系统提示词片段。'


def _extract_js_prompt_fragments(
    modules: list[tuple[str, str]],
    source_path: str,
    version: str,
) -> list[dict]:
    records: list[dict] = []
    seen_texts: set[str] = set()

    for mod_name, src in modules:
        low = src.lower()
        if 'you' not in low and 'should' not in low and 'must' not in low and 'git status' not in src:
            continue
        i = 0
        n = len(src)
        while i < n:
            m = _JS_INTEREST_RE.search(src, i)
            if not m:
                break
            pos = m.start()
            ch = src[pos]
            if ch == '/':
                if pos + 1 < n and src[pos + 1] == '/':
                    nl = src.find('\n', pos + 2)
                    i = n if nl == -1 else nl + 1
                    continue
                if pos + 1 < n and src[pos + 1] == '*':
                    end = src.find('*/', pos + 2)
                    i = n if end == -1 else end + 2
                    continue
                if _is_regex_start(src, pos):
                    j = pos + 1
                    in_cls = False
                    while j < n:
                        c = src[j]
                        if c == '\\':
                            j += 2
                            continue
                        if c == '[':
                            in_cls = True
                        elif c == ']' and in_cls:
                            in_cls = False
                        elif c == '/' and not in_cls:
                            j += 1
                            while j < n and src[j].isalpha():
                                j += 1
                            break
                        elif c == '\n':
                            break
                        j += 1
                    i = j
                    continue
                i = pos + 1
                continue

            if ch in ('"', "'"):
                end = _skip_quote(src, pos, ch, n)
                if end - pos >= 200 or any(a in src[pos:pos + 60] for a in _ANCHOR_SHORT_PROMPTS):
                    val = _normalize_utf8_text(decode_js_string(src[pos:end]))
                    if validate_prompt_text(val) and val not in seen_texts:
                        seen_texts.add(val)
                        cat, rel_out, desc = _classify_prompt_fragment(val, [])
                        header = f'<!--\nsource_module: "{mod_name}"\nccVersion: "{version}"\n-->\n'
                        records.append({
                            'category': cat,
                            'name': slugify(PurePosixPath(rel_out).stem),
                            'rel_path': rel_out,
                            'text': header + val.rstrip() + '\n',
                            'source_path': source_path,
                            'description': desc,
                            'target_vendor': TARGET_CLAUDE_CODE[0],
                            'target_harness': TARGET_CLAUDE_CODE[1],
                        })
                i = end
                continue

            if ch == '`':
                end, pieces, exprs = _scan_template(src, pos, n)
                if sum(len(p) for p in pieces) >= 200 or any(any(a in p for a in _ANCHOR_SHORT_PROMPTS) for p in pieces):
                    dec = [_normalize_utf8_text(decode_js_string('`' + p + '`')) for p in pieces]
                    out = dec[0]
                    for idx_e, piece in enumerate(dec[1:]):
                        out += f'${{var_{idx_e}}}{piece}'
                    if validate_prompt_text(out) and out not in seen_texts:
                        seen_texts.add(out)
                        cat, rel_out, desc = _classify_prompt_fragment(out, exprs)
                        expr_lines = '\n'.join(
                            f'  - var_{idx_e}: {json.dumps(e[:120], ensure_ascii=False)}'
                            for idx_e, e in enumerate(exprs[:20])
                        )
                        expr_block = f'expressions:\n{expr_lines}\n' if expr_lines else ''
                        header = f'<!--\nsource_module: "{mod_name}"\nccVersion: "{version}"\n{expr_block}-->\n'
                        records.append({
                            'category': cat,
                            'name': slugify(PurePosixPath(rel_out).stem),
                            'rel_path': rel_out,
                            'text': header + out.rstrip() + '\n',
                            'source_path': source_path,
                            'description': desc,
                            'target_vendor': TARGET_CLAUDE_CODE[0],
                            'target_harness': TARGET_CLAUDE_CODE[1],
                        })
                i = end
                continue
    return records


def extract_claude_code_npm_from_blobs(
    *,
    sdk_tools_bytes: bytes | None,
    binary_or_js_bytes: bytes | None,
    version: str,
    sdk_source_path: str = 'package/sdk-tools.d.ts',
    bin_source_path: str = 'package/claude',
) -> list[dict]:
    """Pure in-memory entry point used by both live npm collector and offline unit tests."""
    records: list[dict] = []
    if sdk_tools_bytes:
        sdk_text = sdk_tools_bytes.decode('utf-8', 'strict')
        tool_specs = _merge_tool_specs(parse_sdk_tools_dts(sdk_text, source_path=sdk_source_path))
        records.extend(_ir_to_record(s) for s in tool_specs)

    if binary_or_js_bytes:
        modules = unpack_bun_js_modules(binary_or_js_bytes)
        records.extend(_extract_builtin_subagents_from_modules(modules, source_path=bin_source_path))
        records.extend(_extract_js_prompt_fragments(modules, source_path=bin_source_path, version=version))
    return records


def collect_npm_source(source: dict, cache_dir: Path, *, fetch_remote: bool) -> dict:
    """Resolve npm artifacts (cached or fetched) into raw metadata + records for `__main__.py`."""
    npm_pkg = source.get('npm_package', '@anthropic-ai/claude-code')
    bin_pkg = source.get('npm_binary_package', '@anthropic-ai/claude-code-linux-x64')
    if fetch_remote:
        meta = ensure_npm_cache(cache_dir, npm_pkg=npm_pkg, bin_pkg=bin_pkg)
    else:
        meta_path = cache_dir / 'meta.json'
        if not meta_path.is_file():
            raise FileNotFoundError(f'Missing offline npm cache at {meta_path}')
        meta = json.loads(meta_path.read_text(encoding='utf-8'))

    main_meta = meta['main']
    linux_meta = meta.get('linux_x64', {})
    version = str(main_meta['version'])
    wrapper_tgz = cache_dir / 'wrapper.tgz'
    linux_tgz = cache_dir / 'linux-x64.tgz'

    sdk_bytes = _read_tar_member(wrapper_tgz, 'package/sdk-tools.d.ts')
    if sdk_bytes is None and (cache_dir / 'sdk-tools.d.ts').is_file():
        sdk_bytes = (cache_dir / 'sdk-tools.d.ts').read_bytes()
    if sdk_bytes is None:
        raise FileNotFoundError(f'Missing `package/sdk-tools.d.ts` in {cache_dir}')

    bin_bytes = _read_tar_member(linux_tgz, 'package/claude')
    bin_source_path = 'package/claude'
    if bin_bytes is None and (cache_dir / 'cli.js').is_file():
        bin_bytes = (cache_dir / 'cli.js').read_bytes()
        bin_source_path = 'cli.js'

    records = extract_claude_code_npm_from_blobs(
        sdk_tools_bytes=sdk_bytes,
        binary_or_js_bytes=bin_bytes,
        version=version,
        sdk_source_path='package/sdk-tools.d.ts',
        bin_source_path=bin_source_path,
    )

    shasum = str(main_meta.get('dist', {}).get('shasum', ''))
    bin_shasum = str(linux_meta.get('dist', {}).get('shasum', ''))
    npm_commit = f'npm-{version}-{shasum[:12]}' if shasum else f'npm-{version}'
    files_map = {'package/sdk-tools.d.ts': hashlib.sha256(sdk_bytes).hexdigest()}
    if bin_bytes is not None:
        files_map[bin_source_path] = hashlib.sha256(bin_bytes).hexdigest()

    rule_counts = [{
        'category': 'tool-definitions',
        'patterns': ['package/sdk-tools.d.ts'],
        'count': 1,
    }]
    if bin_bytes is not None:
        rule_counts.append({
            'category': 'npm-binary-bundle',
            'patterns': [bin_source_path],
            'count': 1,
        })

    for rec in records:
        rec['_repo'] = source['repo']
        rec['_commit'] = npm_commit
        rec['_source_id'] = source['id']
        rec['_tv'] = TARGET_CLAUDE_CODE[0]
        rec['_th'] = TARGET_CLAUDE_CODE[1]

    notes = list(source.get('notes', []))
    notes.append(f'Extracted statically from `{npm_pkg}@{version}` (wrapper sha1 `{shasum}`, linux-x64 sha1 `{bin_shasum or "n/a"}`).')

    return {
        'tv': TARGET_CLAUDE_CODE[0],
        'th': TARGET_CLAUDE_CODE[1],
        'source_id': source['id'],
        'repo': source['repo'],
        'kind': source['kind'],
        'license': source['license'],
        'commit': npm_commit,
        'branch': f'v{version}',
        'checked_out_branch': f'npm:{npm_pkg}@{version}',
        'primary': bool(source.get('primary')),
        'npm_package': npm_pkg,
        'notes': notes,
        'rules': rule_counts,
        'unclassified_candidates': [],
        'present_files': set(files_map),
        'records': records,
    }
