"""Group verified tool descriptions and their parameter guidance by tool."""
from __future__ import annotations

from collections import defaultdict
from pathlib import PurePosixPath
import re

from . import markdown_c

GENERIC = '静态提取的工具或参数描述字符串'
GOALS = 'packages/agent-modules/goal/src/tool-defs.ts'


def combine(name: str, source_path: str, records: list[dict], description: str) -> dict:
    parts = []
    seen = set()
    for record in records:
        value = record['text'].strip()
        if value and value not in seen:
            seen.add(value)
            parts.append(value)
    return {'category': 'tools', 'name': name, 'text': '\n\n---\n\n'.join(parts) + '\n',
            'source_path': source_path, 'description': description}


def goal_tools(read_blob) -> list[dict]:
    raw = read_blob(GOALS)
    if not raw:
        raise ValueError(f'MiniMax tool definition missing: {GOALS}')
    text = raw.decode('utf-8')
    # These definitions expose one name and its TypeBox parameter descriptions.
    pattern = re.compile(r'(?m)^export const \w+ToolDef = \{\s*\n\s*name:\s*[\'"]([a-z_]+)[\'"],(?P<body>[\s\S]*?)^\} as const satisfies ToolDefinition;')
    matches = list(pattern.finditer(text))
    if {m[1] for m in matches} != {'create_goal', 'update_goal', 'get_goal'}:
        raise ValueError('MiniMax goal tool definitions changed; review their boundaries')
    result = []
    for match in matches:
        name, body = match[1], match['body']
        sections = list(markdown_c._tool_descriptions(GOALS, body))
        if not sections:
            raise ValueError(f'MiniMax {name} description could not be extracted')
        for index, item in enumerate(sections):
            item['text'] = ('## 工具说明\n\n' if index == 0 else f'## 字段说明 {index}\n\n') + item['text']
        result.append(combine(name, GOALS, sections, '同一工具定义内的说明及字段描述；字段名称和动态约束以上游源码为准。'))
    return result


def group(records: list[dict], source_id: str, read_blob) -> list[dict]:
    """Merge only where a tool/source relationship is supported by source evidence."""
    output = []
    grouped = defaultdict(list)
    for record in records:
        if record.get('category') == 'tools':
            grouped[record['source_path']].append(record)
        else:
            output.append(record)

    for path, items in grouped.items():
        if source_id == 'minimax-code' and path == GOALS:
            output.extend(goal_tools(read_blob))
            continue
        curated = [x for x in items if not x.get('description', '').startswith(GENERIC)]
        generic = [x for x in items if x.get('description', '').startswith(GENERIC)]
        if ((source_id == 'step-code' and re.fullmatch(r'packages/coding-agent/src/core/tools/[^/]+\.ts', path)) or
                (source_id == 'minimax-code' and re.fullmatch(r'third_party/pi-mono/packages/coding-agent/src/core/tools/[^/]+\.ts', path))):
            stem = PurePosixPath(path).stem
            data = read_blob(path)
            source = data.decode('utf-8') if data else ''
            if re.search(r'\bname\s*:\s*[\'"]' + re.escape(stem) + r'[\'"]', source):
                output.append(combine(stem, path, items,
                    '上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。'))
                continue
        if len(curated) == 1 and generic:
            record = curated[0].copy()
            combined = combine(record['name'], path, items,
                record.get('description', '') + ' 同文件中可静态提取的字段说明附于后；动态参数未展开。')
            record.update(combined)
            output.append(record)
        else:
            # Multi-tool sources keep independently named, explicitly attributed
            # tool records. Generic aggregate strings cannot safely be assigned.
            if not curated and PurePosixPath(path).name in {'config.ts', 'tool-profile.ts', 'plan-mode-tools.ts', 'index.ts'}:
                generic = [dict(item, category='tool-fragments') for item in generic]
            output.extend(curated if curated else generic)
    return combine_imported_templates(output, source_id, read_blob)


def combine_imported_templates(records: list[dict], source_id: str, read_blob) -> list[dict]:
    """Group runtime-imported Markdown/text fragments with their tool's schema text."""
    if source_id not in ('mimo-code', 'kimi-code'):
        return records
    by_path = defaultdict(list)
    for record in records:
        if record.get('category') == 'tools':
            by_path[record['source_path']].append(record)
    replacements = []
    consumed = set()
    if source_id == 'mimo-code':
        prefix = 'packages/cli/src/tool/'
        for path, schema_records in sorted(by_path.items()):
            if not path.startswith(prefix) or not path.endswith('.ts'):
                continue
            raw = read_blob(path)
            if not raw:
                continue
            source = raw.decode('utf-8')
            source_dir = str(PurePosixPath(path).parent)
            imports = re.findall(r'from\s+[\'"]\./([^\'"]+\.txt)[\'"]', source)
            referenced = [source_dir + '/' + item for item in imports if source_dir + '/' + item in by_path]
            if not referenced:
                continue
            name = PurePosixPath(path).stem.replace('_', '-')
            pieces = []
            for template in referenced:
                for item in by_path[template]:
                    pieces.append({'text': '## 模板：`' + PurePosixPath(template).name + '`\n\n' + item['text']})
            for item in schema_records:
                pieces.append({'text': '## 参数及其他工具说明\n\n' + item['text']})
            record = combine(name, path, pieces,
                '工具源码直接引入的描述模板及参数说明。模板为不同条件的备选或附加内容，未假设全部同时启用。')
            record['evidence_paths'] = referenced
            replacements.append(record)
            consumed.update([path, *referenced])
    else:
        directory = 'packages/agent-core-v2/src/agent/tools/agent/'
        source_path = directory + 'agentTool.ts'
        paths = [directory + name for name in ('agent.md', 'agent-background-enabled.md', 'agent-background-disabled.md')]
        raw = read_blob(source_path)
        source = raw.decode('utf-8') if raw else ''
        if all(path in by_path and PurePosixPath(path).name + '?raw' in source for path in paths):
            pieces = [{'text': '## 模板：`' + PurePosixPath(path).name + '`\n\n' + item['text']}
                      for path in paths for item in by_path[path]]
            record = combine('agent', source_path, pieces,
                'Agent 工具基础说明及后台运行开关对应的条件模板；两种后台分支不能同时启用。')
            record['evidence_paths'] = paths
            replacements.append(record)
            consumed.update(paths)
    return [record for record in records if record.get('category') != 'tools' or record['source_path'] not in consumed] + replacements
