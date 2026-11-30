"""Keep reproducible machine-readable provenance inside a Markdown index."""
import base64
import json
import re


MARKER = 'prompt-archive-manifest-v1:'


def dump_manifest(manifest: dict) -> str:
    payload = json.dumps(manifest, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    encoded = base64.b64encode(payload).decode('ascii')
    lines = ['# 归档来源', '', '以下为本次抽取使用的上游提交与拆分 Harness 目录；逐条来源与条件见各 Harness 的 README 与 assembly.md。', '',
             '| Harness | 类型 | 上游仓库 | 上游提交 | 文件数 | 待检查候选数 |', '| --- | --- | --- | --- | ---: | ---: |']
    for source in manifest['sources']:
        rev = source['commit'] if str(source['commit']).startswith('npm-') else str(source['commit'])[:12]
        lines.append(
            f"| {source['vendor']} / {source['id']} | {source['kind']} | `{source.get('source_id', source['id'])}` | "
            f"`{rev}` | {len(source['files'])} | {len(source['unclassified_candidates'])} |"
        )
    lines.extend(['', '机器可读索引保存在本文件的 HTML 注释中。', '', f'<!-- {MARKER}{encoded} -->', ''])
    return '\n'.join(lines)


def load_manifest(markdown: str) -> dict:
    found = re.findall(r'<!--\s*' + re.escape(MARKER) + r'([A-Za-z0-9+/=]+)\s*-->', markdown)
    if len(found) != 1:
        raise ValueError('missing or ambiguous Markdown manifest')
    try:
        value = json.loads(base64.b64decode(found[0], validate=True))
    except (ValueError, UnicodeError) as exc:
        raise ValueError('invalid Markdown manifest') from exc
    if not isinstance(value, dict) or value.get('format_version') not in (1, 2) or not isinstance(value.get('sources'), list):
        raise ValueError('invalid Markdown manifest structure')
    return value
