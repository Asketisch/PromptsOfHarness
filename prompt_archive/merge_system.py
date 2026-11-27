"""Present verified prompt assemblies together and group unassembled fragments."""
from __future__ import annotations

from collections.abc import Iterable


VARIANTS = {
    'zcode': ('zcode-main-system-prompt', 'ZCode 主会话的两种消息投影；两种场景互斥，不应连接起来发送。'),
    'grok-build': ('grok-system-prompts', 'Grok 默认、Codex 覆盖和子代理是不同场景；各场景内部按调用顺序排列。'),
    'mimo-code': ('mimo-system-prompts', 'MiMo 默认和 Codex harness 是互斥场景；各场景内部按调用顺序排列。'),
    'minimax-code': ('minimax-system-prompts', 'MiniMax tui、coding 和 work 是不同产品模式；各场景内部按调用顺序排列。'),
}


def _unique(values: Iterable[str]) -> list[str]:
    return list(dict.fromkeys(values))


def _group(name: str, records: list[dict], category: str, introduction: str, ordered: bool) -> dict:
    """Group alternatives or unrelated fragments without asserting a fake order."""
    if not records:
        raise ValueError('cannot group empty prompt records')
    sections = ['# ' + name, '', '> ' + introduction, '']
    for record in records:
        title = record['name'].replace('-', ' ')
        description = ' '.join(str(record.get('description', '')).split())
        sections += [f'## {title}', '', f"> 来源：`{record['source_path']}`。{description}", '', record['text'].rstrip(), '']
    evidence = _unique(path for record in records for path in
                       [record['source_path'], *record.get('evidence_paths', [])])
    return {'category': category, 'name': name, 'text': '\n'.join(sections).rstrip() + '\n',
            'source_path': records[0]['source_path'], 'evidence_paths': evidence,
            'description': introduction, 'runtime_order_known': ordered}


def consolidate(source_id: str, kind: str, records: list[dict]) -> list[dict]:
    """One assembled file per model, retaining unrelated prompts in one reference file."""
    if source_id == 'claude-code-system-prompts':
        parts = [r for r in records if r['category'] == 'system-prompts']
        other = [r for r in records if r['category'] != 'system-prompts']
        if not parts:
            raise ValueError('Claude Code system-prompt components are missing')
        other.append(_group('claude-code-unassembled-system-prompt-components', parts, 'system-prompts',
            '第三方仓库提供的是多个不同场景的独立片段，没有可靠的完整模型提示词顺序；以下标题只用于查找，不代表运行时拼接顺序。', False))
        return other
    if kind != 'official':
        # Community files are snapshots of distinct products, models, or versions;
        # merging them would create a prompt that was never used.
        return records

    assembled = [r for r in records if r['category'] == 'assembled-system-prompts']
    if not assembled:
        return records
    originals = [r for r in records if r['category'] in ('system-prompts', 'mode-prompts')]
    output = [r for r in records if r['category'] not in ('system-prompts', 'mode-prompts', 'assembled-system-prompts')]
    full_texts = [r['text'] for r in assembled]
    incorporated, separate = [], []
    for record in originals:
        content = record['text'].strip()
        (incorporated if content and any(content in full for full in full_texts) else separate).append(record)
    for record in incorporated:
        content = record['text'].strip()
        for item in assembled:
            if content in item['text']:
                item['evidence_paths'] = _unique([*item.get('evidence_paths', []), record['source_path']])
    if source_id in VARIANTS and len(assembled) > 1:
        name, intro = VARIANTS[source_id]
        output.append(_group(name, assembled, 'system-prompts', intro, True))
    else:
        for record in assembled:
            output.append(dict(record, category='system-prompts', runtime_order_known=True))
    if separate:
        output.append(_group('other-independent-system-prompts', separate, 'other-prompts',
            '这些是其他角色、模式、独立任务或动态片段，未证实属于同一次模型请求。标题顺序仅供查找，不代表运行时顺序。', False))
    return output
