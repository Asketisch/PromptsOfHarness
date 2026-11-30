"""Dynamic prompt & tool preview assembler reading extracted harness archives."""
from __future__ import annotations

import json
from pathlib import Path
import re

from .common import slugify


SLOT_MARKER_RE = re.compile(r'<!--\s*slot:\s*([a-z0-9_]+)\s*-->')
ASSEMBLY_JSON_RE = re.compile(r'<!--\s*prompt-archive-assembly-v1:(\{.*\})\s*-->')


def _load_assembly(harness_dir: Path) -> dict:
    asm_file = harness_dir / 'assembly.md'
    if not asm_file.is_file():
        raise FileNotFoundError(f'Missing assembly spec: {asm_file}')
    text = asm_file.read_text(encoding='utf-8')
    m = ASSEMBLY_JSON_RE.search(text)
    if not m:
        raise ValueError(f'Invalid assembly metadata marker in {asm_file}')
    return json.loads(m[1])


def _pick_system_prompt(sys_dir: Path, model: str | None) -> tuple[str, str]:
    candidates = sorted(p for p in sys_dir.glob('*.md') if p.is_file())
    if not candidates:
        raise FileNotFoundError(f'No system prompt files in {sys_dir}')
    if model is None:
        chosen = candidates[0]
        return chosen.stem, chosen.read_text(encoding='utf-8')
    target_slug = slugify(model)
    for p in candidates:
        if p.stem == target_slug or p.stem == model:
            return p.stem, p.read_text(encoding='utf-8')
    for p in candidates:
        if target_slug in p.stem:
            return p.stem, p.read_text(encoding='utf-8')
    available = ', '.join(p.stem for p in candidates)
    raise ValueError(f'Model/mode `{model}` not found in {sys_dir}. Available: {available}')


def _summarize_markdown_section(path: Path, max_chars: int = 800) -> str:
    text = path.read_text(encoding='utf-8').strip()
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + '\n...'


def _collect_tools_block(harness_dir: Path, selected: list[str] | None) -> list[dict]:
    tools_dir = harness_dir / 'tools'
    if not tools_dir.is_dir():
        return []
    files = sorted(tools_dir.glob('*.md'))
    if selected is not None:
        wanted = {slugify(x) for x in selected}
        files = [p for p in files if p.stem in wanted or slugify(p.stem) in wanted]
    return [{'name': p.stem, 'path': p.name, 'content': p.read_text(encoding='utf-8')} for p in files]


def _collect_subagents_block(harness_dir: Path, selected: list[str] | None) -> str:
    sub_dir = harness_dir / 'subagents'
    if not sub_dir.is_dir():
        return ''
    dirs = sorted(d for d in sub_dir.iterdir() if d.is_dir() and (d / 'prompt.md').is_file())
    if selected is not None:
        wanted = {slugify(x) for x in selected}
        dirs = [d for d in dirs if d.name in wanted]
    if not dirs:
        return ''
    lines = ['## Agents', '']
    for d in dirs:
        prompt_text = (d / 'prompt.md').read_text(encoding='utf-8')
        trigger = ''
        m = re.search(r'## Trigger / When to Use\r?\n\r?\n([\s\S]*?)(?:\r?\n## |\Z)', prompt_text)
        if m:
            trigger = ' '.join(m[1].split())
        tools_line = ''
        cfg_file = d / 'tool-config.md'
        if cfg_file.is_file():
            tm = re.search(r'\| Allowed Tools \| ([^\n]+) \|', cfg_file.read_text(encoding='utf-8'))
            if tm:
                tools_line = f' (Tools: {tm[1].strip()})'
        lines.append(f'- `{d.name}` (`subagents/{d.name}/prompt.md`): {trigger[:260]}{tools_line}')
    return '\n'.join(lines)


def _collect_mcp_block(harness_dir: Path, selected: list[str] | None) -> str:
    mcp_dir = harness_dir / 'mcp'
    if not mcp_dir.is_dir():
        return ''
    parts: list[str] = []
    if (mcp_dir / 'protocol.md').is_file() and selected is None:
        parts.append((mcp_dir / 'protocol.md').read_text(encoding='utf-8').strip())
    srv_dir = mcp_dir / 'servers'
    if srv_dir.is_dir():
        files = sorted(srv_dir.glob('*.md'))
        if selected is not None:
            wanted = {slugify(x) for x in selected}
            files = [p for p in files if p.stem in wanted]
        for p in files:
            parts.append(p.read_text(encoding='utf-8').strip())
    return '\n\n'.join(p for p in parts if p)


def _collect_skills_block(harness_dir: Path, selected: list[str] | None) -> str:
    skills_dir = harness_dir / 'skills'
    if not skills_dir.is_dir():
        return ''
    entries = sorted(skills_dir.rglob('SKILL.md'))
    if selected is not None:
        wanted = {slugify(x) for x in selected}
        entries = [p for p in entries if p.parent.name in wanted or slugify(p.parent.name) in wanted]
    if not entries:
        return ''
    lines = ['## Skills', '']
    for entry in entries:
        rel_dir = entry.parent.relative_to(skills_dir).as_posix()
        text = entry.read_text(encoding='utf-8')
        dm = re.search(r'^description:\s*(.+)$', text, re.M)
        desc = dm[1].strip().strip('"\'') if dm else ''
        scripts = sorted(
            f.relative_to(entry.parent).as_posix()
            for f in entry.parent.rglob('*')
            if f.is_file() and f.name != 'SKILL.md' and '/scripts/' in f.as_posix()
        )
        script_note = f' [scripts: {", ".join(scripts[:4])}]' if scripts else ''
        lines.append(f'- `{entry.parent.name}` (`skills/{rel_dir}/SKILL.md`){script_note}: {desc[:220]}')
    return '\n'.join(lines)


def assemble_prompt(
    archive_dir: Path,
    harness: str,
    *,
    model: str | None = None,
    tools: list[str] | None = None,
    subagents: list[str] | None = None,
    skills: list[str] | None = None,
    mcp: list[str] | None = None,
) -> dict:
    """Assemble a request preview from split archive artifacts in harness injection order."""
    harness_dir = archive_dir / harness
    meta = _load_assembly(harness_dir)
    selected_model, system_text = _pick_system_prompt(harness_dir / 'system-prompts', model)

    tool_items = _collect_tools_block(harness_dir, tools)
    tools_md = '\n\n'.join(item['content'].strip() for item in tool_items)
    subagents_md = _collect_subagents_block(harness_dir, subagents)
    mcp_md = _collect_mcp_block(harness_dir, mcp)
    skills_md = _collect_skills_block(harness_dir, skills)

    slot_payloads = {
        'subagents': subagents_md,
        'mcp_instructions': mcp_md,
        'skills_catalog': skills_md,
        'tools': tools_md,
    }

    # Replace explicit `<!-- slot: name -->` markers in place if present.
    remaining = dict(slot_payloads)
    def replace_slot(match: re.Match[str]) -> str:
        key = match[1]
        val = remaining.pop(key, '')
        return val if val else f'<!-- empty slot: {key} -->'

    rendered_system = SLOT_MARKER_RE.sub(replace_slot, system_text).rstrip()

    messages = [{'role': meta['message_role'], 'channel': meta['slots'][0]['channel'], 'content': rendered_system}]
    ordered_payloads = []
    for slot_info in meta['slots'][1:]:
        slot_id = slot_info['slot']
        if slot_id in remaining and remaining[slot_id]:
            ordered_payloads.append({
                'slot': slot_id,
                'channel': slot_info['channel'],
                'loading': slot_info['loading'],
                'content': remaining[slot_id],
            })

    return {
        'harness': meta['harness'],
        'model': selected_model,
        'message_role': meta['message_role'],
        'messages': messages,
        'side_channels': ordered_payloads,
        'tools_count': len(tool_items),
        'tool_names': [item['name'] for item in tool_items],
    }


def format_assembled_text(result: dict) -> str:
    """Render assembled payload as readable Markdown preview for terminal inspection."""
    lines = [
        f"# Assembled Preview: `{result['harness']}` (model: `{result['model']}`)",
        '',
        f"- Primary Role: `{result['message_role']}`",
        f"- Active Tools Loaded: {result['tools_count']}",
        '',
    ]
    for idx, msg in enumerate(result['messages']):
        lines.extend([
            f"## Message [{idx}] (`role: {msg['role']}`, `channel: {msg['channel']}`)",
            '',
            msg['content'],
            '',
        ])
    for chan in result['side_channels']:
        lines.extend([
            f"## Channel: `{chan['slot']}` (`{chan['channel']}` · {chan['loading']})",
            '',
            chan['content'],
            '',
        ])
    return '\n'.join(lines).rstrip() + '\n'
