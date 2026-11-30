"""Shared stdlib helpers for static prompt/schema parsing and YAML rendering."""
from __future__ import annotations

import json
import re


SLUG_RE = re.compile(r'[^a-z0-9._-]+')
JS_STRING_RE = re.compile(r"""(?:"(?:\\[\s\S]|[^"\\\r\n])*"|'(?:\\[\s\S]|[^'\\\r\n])*'|`(?:\\[\s\S]|[^`\\])*`)""")


def slugify(value: str) -> str:
    cleaned = SLUG_RE.sub('-', value.strip().lower()).strip('.-')
    return cleaned or 'item'


def read_utf8(read_blob, path: str) -> str:
    raw = read_blob(path)
    return raw.decode('utf-8', 'strict') if raw else ''


def decode_js_string(literal: str) -> str:
    """Decode reviewed JS/TS escape sequences while keeping template expressions intact."""
    if len(literal) < 2 or literal[0] not in ('"', "'", '`'):
        return literal
    body = literal[1:-1]
    escapes = {
        'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f',
        'v': '\v', '0': '\0', '\\': '\\', "'": "'", '"': '"', '`': '`', '$': '$',
    }
    pattern = re.compile(r'\\(\r?\n|u\{[0-9a-fA-F]+\}|u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|[\s\S])')

    def replace(match: re.Match[str]) -> str:
        token = match[1]
        if token in ('\n', '\r\n'):
            return ''
        if token.startswith(('u', 'x')) and len(token) > 1:
            return chr(int(token[1:].strip('{}'), 16))
        return escapes.get(token, token)

    return pattern.sub(replace, body)


def decode_js_string_expr(expr: str) -> str:
    """Decode single JS string, literal `+` concatenation, or `[...].join("\\n")`."""
    stripped = expr.strip()
    join_match = re.fullmatch(r'\[([\s\S]*?)\]\.join\(\s*["\']\\n["\']\s*\)(\s*\+\s*["\']\\n["\'])?', stripped)
    if join_match:
        parts = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(join_match[1])]
        text = '\n'.join(parts)
        return text + ('\n' if join_match[2] else '')
    parts = [decode_js_string(m[0]) for m in JS_STRING_RE.finditer(stripped)]
    return ''.join(parts) if parts else stripped


def extract_balanced(text: str, start: int, open_ch: str = '{', close_ch: str = '}') -> tuple[str, int] | None:
    """Return substring from start (inclusive) to matching close_ch (inclusive) and end index."""
    if start < 0 or start >= len(text) or text[start] != open_ch:
        return None
    depth = 0
    i = start
    n = len(text)
    while i < n:
        c = text[i]
        if c in ('"', "'", '`'):
            quote = c
            i += 1
            while i < n:
                ch = text[i]
                if ch == '\\':
                    i += 2
                    continue
                if ch == quote:
                    break
                i += 1
            i += 1
            continue
        if text.startswith('//', i):
            nl = text.find('\n', i)
            i = n if nl < 0 else nl + 1
            continue
        if text.startswith('/*', i):
            end = text.find('*/', i + 2)
            i = n if end < 0 else end + 2
            continue
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return text[start:i + 1], i + 1
        i += 1
    return None


def _parse_yaml_scalar(raw: str) -> object:
    val = raw.strip()
    if val in ('true', 'True'):
        return True
    if val in ('false', 'False'):
        return False
    if val in ('null', '~', ''):
        return None
    if val.startswith('[') and val.endswith(']'):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_yaml_scalar(part) for part in inner.split(',')]
    if (val.startswith("'") and val.endswith("'")) and len(val) >= 2:
        return val[1:-1].replace("''", "'")
    if (val.startswith('"') and val.endswith('"')) and len(val) >= 2:
        try:
            return json.loads(val)
        except ValueError:
            return val[1:-1]
    if re.fullmatch(r'-?\d+', val):
        return int(val)
    if re.fullmatch(r'-?\d+\.\d+', val):
        return float(val)
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Parse lightweight YAML frontmatter delimited by `---` lines."""
    match = re.match(r'^---\r?\n([\s\S]*?)\r?\n---\r?\n?', text)
    if not match:
        return {}, text
    header_lines = match[1].splitlines()
    body = text[match.end():]
    data: dict[str, object] = {}
    i = 0
    while i < len(header_lines):
        line = header_lines[i]
        if not line.strip() or line.lstrip().startswith('#'):
            i += 1
            continue
        kv = re.match(r'^([A-Za-z0-9_.-]+):(?:\s*(.*))?$', line)
        if not kv:
            i += 1
            continue
        key, rest = kv[1], (kv[2] or '').strip()
        if rest in ('>-', '>', '|-', '|'):
            fold = rest.startswith('>')
            block: list[str] = []
            i += 1
            while i < len(header_lines) and (header_lines[i].startswith(('  ', '\t')) or not header_lines[i].strip()):
                block.append(header_lines[i].lstrip() if fold else re.sub(r'^  ', '', header_lines[i]))
                i += 1
            joined = ' '.join(s for s in block if s) if fold else '\n'.join(block).strip()
            data[key] = joined
            continue
        if not rest:
            items: list[object] = []
            submap: dict[str, object] = {}
            is_list = False
            i += 1
            while i < len(header_lines) and (header_lines[i].startswith(('  ', '\t')) or not header_lines[i].strip()):
                sub = header_lines[i].strip()
                if not sub:
                    i += 1
                    continue
                if sub.startswith('- '):
                    is_list = True
                    items.append(_parse_yaml_scalar(sub[2:]))
                elif ':' in sub and not is_list:
                    sk, sv = sub.split(':', 1)
                    submap[sk.strip()] = _parse_yaml_scalar(sv)
                i += 1
            data[key] = items if is_list else (submap if submap else None)
            continue
        data[key] = _parse_yaml_scalar(rest)
        i += 1
    return data, body


def _yaml_scalar(value: object) -> str:
    if isinstance(value, bool):
        return 'true' if value else 'false'
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if (not text or any(ch in text for ch in (':', '#', '\n', '"', "'", '{', '}', '[', ']', ',', '`'))
            or text.startswith(('-', '>', '|', '*', '&', '!'))
            or text.lower() in ('true', 'false', 'null', 'yes', 'no')):
        return json.dumps(text, ensure_ascii=False)
    return text


def dump_frontmatter(fields: dict[str, object]) -> str:
    """Render deterministic YAML frontmatter block."""
    lines = ['---']
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, (list, tuple)):
            if not value:
                lines.append(f'{key}: []')
            else:
                lines.append(f'{key}:')
                for item in value:
                    lines.append(f'  - {_yaml_scalar(item)}')
        elif isinstance(value, dict):
            if not value:
                lines.append(f'{key}: {{}}')
            else:
                lines.append(f'{key}:')
                for k, v in value.items():
                    if v is not None:
                        lines.append(f'  {k}: {_yaml_scalar(v)}')
        else:
            lines.append(f'{key}: {_yaml_scalar(value)}')
    lines.append('---')
    return '\n'.join(lines)
