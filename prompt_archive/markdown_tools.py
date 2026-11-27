"""Extract statically literal tool and parameter descriptions from TypeScript.

This deliberately does not evaluate expressions, follow imports, or execute source.
It scans only explicit tool-definition inputs selected by the source adapters.
"""
from __future__ import annotations

import hashlib
import re


class UnknownLiteral(ValueError):
    pass


def decode_string(source: str, start: int) -> tuple[str | None, int]:
    quote = source[start]
    i = start + 1
    output = []
    dynamic = False
    escapes = {'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f',
               'v': '\v', '0': '\0', '\\': '\\', "'": "'", '"': '"', '`': '`'}
    while i < len(source):
        c = source[i]
        if c == quote:
            return (None if dynamic else ''.join(output)), i + 1
        if quote == '`' and source.startswith('${', i):
            dynamic = True
        if c == '\\':
            i += 1
            if i >= len(source):
                raise UnknownLiteral('truncated escape')
            escaped = source[i]
            if escaped in escapes:
                output.append(escapes[escaped]); i += 1
            elif escaped in ('x', 'u'):
                length = 2 if escaped == 'x' else 4
                digits = source[i + 1:i + 1 + length]
                if len(digits) != length or not re.fullmatch(r'[0-9a-fA-F]+', digits):
                    dynamic = True; i += 1
                else:
                    output.append(chr(int(digits, 16))); i += length + 1
            elif escaped in '\r\n':
                if escaped == '\r' and i + 1 < len(source) and source[i + 1] == '\n':
                    i += 1
                i += 1
            else:
                dynamic = True; i += 1
            continue
        if c in '\r\n' and quote != '`':
            raise UnknownLiteral('newline in quoted literal')
        output.append(c); i += 1
    raise UnknownLiteral('unterminated literal')


def tokens(source: str):
    """Tokenize enough JS/TS to ignore comments and unrelated string contents."""
    i = 0
    while i < len(source):
        c = source[i]
        if c.isspace():
            i += 1; continue
        if source.startswith('//', i):
            end = source.find('\n', i + 2)
            i = len(source) if end < 0 else end + 1
            continue
        if source.startswith('/*', i):
            end = source.find('*/', i + 2)
            if end < 0:
                return
            i = end + 2; continue
        if c in "'\"`":
            try:
                value, end = decode_string(source, i)
            except UnknownLiteral:
                return
            yield ('string', value)
            i = end; continue
        match = re.match(r'[A-Za-z_$][A-Za-z0-9_$]*', source[i:])
        if match:
            value = match.group()
            yield ('identifier', value)
            i += len(value); continue
        yield ('punct', c)
        i += 1


def extract_literals(source: str) -> list[tuple[str, str]]:
    stream = list(tokens(source))
    result = []
    seen = set()
    for i, (kind, word) in enumerate(stream):
        label = None
        start = None
        if kind == 'identifier' and word == 'description' and i + 2 < len(stream) and stream[i + 1][1] == ':':
            label, start = '描述', i + 2
        elif kind == 'identifier' and word == 'describe' and i > 0 and stream[i - 1][1] == '.' and i + 2 < len(stream) and stream[i + 1][1] == '(':
            label, start = '参数描述', i + 2
        elif kind == 'identifier' and (word.endswith('_DESCRIPTION') or word.startswith('DESCRIPTION_') or word.endswith('ToolDescription')) and i + 2 < len(stream) and stream[i + 1][1] == '=':
            label, start = '工具描述', i + 2
        if start is None or start + 1 >= len(stream) or stream[start][0] != 'string':
            continue
        value = stream[start][1]
        if not value or not value.strip() or stream[start + 1][1] not in (',', ')', ';', '}'):
            continue
        key = (label, value)
        if key not in seen:
            seen.add(key); result.append(key)
    return result


def extract(read_blob, paths: list[str]) -> list[dict]:
    records = []
    for path in sorted(paths):
        if not path.endswith(('.ts', '.tsx', '.js', '.mjs')):
            continue
        raw = read_blob(path)
        if raw is None:
            continue
        try:
            snippets = extract_literals(raw.decode('utf-8'))
        except UnicodeDecodeError:
            continue
        if not snippets:
            continue
        text = '\n\n'.join(f'## {label} {i}\n\n{value}' for i, (label, value) in enumerate(snippets, 1)) + '\n'
        name = re.sub(r'[^A-Za-z0-9._-]+', '-', path.rsplit('/', 1)[-1].rsplit('.', 1)[0]) + '-' + hashlib.sha256(path.encode()).hexdigest()[:12]
        records.append({'category': 'tools', 'name': name, 'text': text, 'source_path': path,
                        'description': '静态提取的工具或参数描述字符串；动态表达式未执行，条目不保证覆盖所有参数。'})
    return records
