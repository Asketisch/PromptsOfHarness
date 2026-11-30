"""Normalize split system-prompt files per model/mode and preserve layer provenance."""
from __future__ import annotations

from collections.abc import Iterable
import re

from .common import slugify


OTHER_KEYWORDS = ('compact', 'summarization', 'summary', 'review', 'greeting', 'desktop-task', 'workflow', 'dream', 'distill')


def _unique(values: Iterable[str]) -> list[str]:
    return list(dict.fromkeys(values))


def normalize_system_slug(source_id: str, raw_name: str, model: str | None = None) -> str:
    """Turn verbose fixture/assembly names into concise model/mode filenames under system-prompts/."""
    name = slugify(raw_name)
    if source_id == 'codex':
        name = re.sub(r'^bundled-(.+)-base-instructions(?:-assembly)?$', r'\1', name)
    elif source_id == 'gemini-cli':
        name = re.sub(r'^fixture-(.+)-system-instructions$', r'\1', name)
    elif source_id == 'qwen-code':
        name = re.sub(r'^qwen-core-base-(.+)-assembly$', r'\1', name)
        name = re.sub(r'^qwen-core-base-', '', name)
    elif source_id == 'deepseek-harness':
        name = re.sub(r'-assembly$', '', name)
    elif source_id == 'zcode':
        name = re.sub(r'^zcode-', '', name)
    elif source_id == 'kimi-code':
        if name == 'kimi-default-agent-template':
            name = 'default'
    elif source_id == 'grok-build':
        name = re.sub(r'^grok-(.+)-extend$', r'\1', name)
    elif source_id == 'mimo-code':
        name = re.sub(r'^mimo-(.+)-assembly$', r'\1', name)
    elif source_id == 'minimax-code':
        name = re.sub(r'^minimax-(.+)-interactive$', r'\1', name)
    elif source_id == 'step-code':
        if name == 'stepcode-cli-default':
            name = 'cli-default'
    if model and not name:
        name = slugify(model)
    return name


def _dedup_name(used: set[str], base: str) -> str:
    candidate = base
    idx = 2
    while candidate in used:
        candidate = f'{base}-{idx}'
        idx += 1
    used.add(candidate)
    return candidate


def consolidate(source_id: str, kind: str, records: list[dict]) -> list[dict]:
    """Keep each model/mode system prompt separate, attribute incorporated fragments, and organize layers cleanly."""
    if source_id in ('system-prompts-leaks', 'claude-code-system-prompts') or kind != 'official':
        return records

    assembled = [r for r in records if r.get('category') == 'assembled-system-prompts']
    originals = [r for r in records if r.get('category') in ('system-prompts', 'mode-prompts')]
    passthrough = [
        r for r in records
        if r.get('category') not in ('system-prompts', 'mode-prompts', 'assembled-system-prompts')
    ]

    if not assembled:
        out = list(passthrough)
        for rec in originals:
            slug = normalize_system_slug(source_id, rec['name'], rec.get('model'))
            updated = dict(rec, category='system-prompts', name=slug, rel_path=rec.get('rel_path', f'{slug}.md'))
            out.append(updated)
        return out

    used_sys: set[str] = set()
    used_layers: set[str] = set()
    used_other: set[str] = set()
    full_texts = [r['text'] for r in assembled]

    # Attribute verbatim-included fragments onto assembled prompts so evidence chain remains intact.
    incorporated: list[dict] = []
    separate: list[dict] = []
    for record in originals:
        content = record['text'].strip()
        if content and any(content in full for full in full_texts):
            incorporated.append(record)
        else:
            separate.append(record)

    final_assembled: list[dict] = []
    for item in assembled:
        ev = list(item.get('evidence_paths', []))
        for inc in incorporated:
            if inc['text'].strip() in item['text']:
                ev.append(inc['source_path'])
        slug = _dedup_name(used_sys, normalize_system_slug(source_id, item['name'], item.get('model')))
        final_assembled.append(dict(
            item,
            category='system-prompts',
            name=slug,
            rel_path=f'{slug}.md',
            evidence_paths=_unique(ev),
            runtime_order_known=True,
        ))

    extra_records: list[dict] = []
    for record in separate:
        raw_slug = slugify(record['name'])
        is_other = any(kw in raw_slug for kw in OTHER_KEYWORDS)
        if is_other:
            slug = _dedup_name(used_other, raw_slug)
            extra_records.append(dict(record, category='other-prompts', name=slug, rel_path=f'{slug}.md'))
        else:
            slug = _dedup_name(used_layers, raw_slug)
            extra_records.append(dict(record, category='system-prompts', name=f'layer-{slug}', rel_path=f'layers/{slug}.md'))

    return [*passthrough, *final_assembled, *extra_records]
