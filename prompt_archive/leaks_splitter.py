"""Split third-party monolithic prompt leaks into pure system prompts, tools, MCP, and layers."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable
from pathlib import PurePosixPath
import re

from .common import read_utf8, slugify
from .tool_schema import ToolSpecIR, _ir_to_record, _merge_tool_specs, params_from_json_schema


Reader = Callable[[str], bytes | None]

MUSE_AGENT_LAYERS = {
    'AGENTS.md', 'HEARTBEAT.md', 'IDENTITY.md', 'MEMORY.md',
    'PROACTIVE_PREFERENCES.md', 'SOUL.md', 'TOOLS.md', 'USER.md',
}
PIEBALD_CORE_SUBAGENTS = {
    'agent-prompt-explore.md',
    'agent-prompt-plan-mode-enhanced.md',
    'agent-prompt-general-purpose.md',
    'agent-prompt-claude-code-guide.md',
    'agent-prompt-status-line-setup.md',
    'agent-prompt-worker-fork.md',
    'agent-prompt-web-reading-specialist.md',
    'agent-prompt-background-job-agent-instructions.md',
    'agent-prompt-coordinator-worker-instructions.md',
}


def _parse_fenced_schema(block: str) -> tuple[dict | None, str]:
    """Extract first fenced JSON/YAML schema block from a tool markdown section."""
    m = re.search(r'```(?:yaml|json)?\r?\n(\{[\s\S]*?\})\r?\n```', block)
    if not m:
        return None, ''
    raw = m[1].strip()
    import json
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, dict):
            return parsed, raw
    except ValueError:
        pass

    # Some community snapshots render unescaped quotes inside `"description": "... "1-5" ..."`.
    # Recover `properties` and `required` losslessly with line-level & brace-level matching.
    from .common import extract_balanced
    pm = re.search(r'"properties"\s*:\s*\{', raw)
    props: dict[str, dict] = {}
    if pm:
        pbal = extract_balanced(raw, pm.end() - 1, '{', '}')
        if pbal:
            inner = pbal[0][1:-1]
            pos = 0
            while pos < len(inner):
                km = re.search(r'"([A-Za-z0-9_.-]+)"\s*:\s*\{', inner[pos:])
                if not km:
                    break
                pname = km[1]
                bstart = pos + km.end() - 1
                sub = extract_balanced(inner, bstart, '{', '}')
                if not sub:
                    break
                pblock = sub[0]
                pos = sub[1]
                tm = re.search(r'"type"\s*:\s*"([^"]+)"', pblock)
                em = re.search(r'"enum"\s*:\s*\[([^\]]+)\]', pblock)
                dm = re.search(r'"description"\s*:\s*"(.*)",?\s*$', pblock, re.M)
                pinfo: dict[str, object] = {}
                if tm:
                    pinfo['type'] = tm[1]
                if em:
                    pinfo['enum'] = [s.strip().strip('"') for s in em[1].split(',') if s.strip()]
                if dm:
                    pinfo['description'] = dm[1]
                props[pname] = pinfo
    req_m = re.search(r'"required"\s*:\s*\[([\s\S]*?)\]', raw)
    req = re.findall(r'"([A-Za-z0-9_.-]+)"', req_m[1]) if req_m else []
    if props:
        return {'properties': props, 'required': req}, raw
    return None, raw


def _split_h2_tools(
    tools_text: str,
    harness: str,
    target: tuple[str, str],
    source_path: str,
) -> tuple[str, list[ToolSpecIR], dict[str, list[tuple[str, str]]]]:
    """Split `# Tools` `## <ToolName>` blocks into regular tools and `mcp__<server>__<tool>` groups."""
    matches = list(re.finditer(r'(?m)^## (?:[0-9]+\.[0-9]+\s+)?([A-Za-z0-9_:*.-]+)\s*$', tools_text))
    if not matches:
        return tools_text.strip(), [], {}

    preamble = tools_text[:matches[0].start()].strip()
    tool_specs: list[ToolSpecIR] = []
    mcp_tools: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for idx, m in enumerate(matches):
        tool_name = m[1]
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(tools_text)
        block = tools_text[m.end():end].strip()

        if tool_name.startswith('mcp__'):
            rest = tool_name[len('mcp__'):]
            parts = rest.split('__', 1)
            server = parts[0] if len(parts) == 2 else 'default'
            mcp_tools[server].append((tool_name, block))
            continue

        schema_dict, raw_schema = _parse_fenced_schema(block)
        # Unwrap `{ "name": ..., "parameters": { ... } }` used in Antigravity snapshots
        schema_obj = schema_dict.get('parameters', schema_dict) if isinstance(schema_dict, dict) else {}
        if not isinstance(schema_obj, dict):
            schema_obj = {}
        desc_only = re.sub(r'\n*```(?:yaml|json)?\r?\n\{[\s\S]*?\}\r?\n```\s*$', '', block).strip()
        if isinstance(schema_dict, dict) and not desc_only and isinstance(schema_dict.get('description'), str):
            desc_only = schema_dict['description']

        model_hint = PurePosixPath(source_path).stem
        for pref in ('claude-code-', 'claude-'):
            if model_hint.startswith(pref):
                model_hint = model_hint[len(pref):]
                break

        tool_specs.append(ToolSpecIR(
            tool=tool_name.replace('.', '_'),
            harness=harness,
            source_path=source_path,
            schema_origin='json-schema-snapshot',
            output_contract='unstructured-text',
            description_sections=[(model_hint, desc_only)] if desc_only else [],
            input_params=params_from_json_schema(schema_obj),
            raw_input_schema=raw_schema,
            raw_input_lang='json',
            output_summary=['Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.'],
            models=[model_hint],
            target=target,
        ))
    return preamble, tool_specs, mcp_tools


def _replace_section(text: str, heading_pattern: str, stop_patterns: tuple[str, ...], slot_comment: str) -> tuple[str, str | None]:
    """Extract section matching heading_pattern until first stop_pattern, replacing with slot_comment."""
    m = re.search(heading_pattern, text, re.M)
    if not m:
        return text, None
    body_start = m.start()
    rest = text[m.end():]
    stop_offset = len(rest)
    for pat in stop_patterns:
        sm = re.search(pat, rest, re.M)
        if sm and sm.start() < stop_offset:
            stop_offset = sm.start()
    extracted = text[body_start:m.end() + stop_offset].strip()
    new_text = text[:body_start] + slot_comment + '\n\n' + text[m.end() + stop_offset:].lstrip()
    return new_text, extracted


def _split_claude_code_snapshot(path: str, text: str) -> tuple[list[dict], list[ToolSpecIR], dict[str, list[str]]]:
    target = ('Anthropic', 'claude-code')
    stem = PurePosixPath(path).stem.removeprefix('claude-code-')
    body = re.sub(r'^# System prompt\r?\n+', '', text.strip())

    # 1. Strip # Tools to EOF
    body, tools_section = _replace_section(body, r'^# Tools\s*$', (), '<!-- slot: tools -->')
    # 2. Strip ## Agents, ## MCP Server Instructions, ## Skills
    body, agents_sec = _replace_section(
        body, r'^## Agents\s*$', (r'^## ', r'^While auto mode', r"^Today's date is ", r'^<!-- slot:'),
        '<!-- slot: subagents -->',
    )
    body, mcp_sec = _replace_section(
        body, r'^## MCP Server Instructions\s*$', (r'^## (?!#)', r'^While auto mode', r"^Today's date is ", r'^<!-- slot:'),
        '<!-- slot: mcp_instructions -->',
    )
    body, skills_sec = _replace_section(
        body, r'^## Skills\s*$', (r'^While auto mode', r"^Today's date is ", r'^# ', r'^<!-- slot:'),
        '<!-- slot: skills_catalog -->',
    )

    records: list[dict] = [{
        'category': 'system-prompts',
        'name': slugify(stem),
        'rel_path': f'{slugify(stem)}.md',
        'text': body.rstrip() + '\n',
        'source_path': path,
        'description': 'Claude Code 第三方快照核心系统提示词（已剥离内联 Tools / Agents / MCP / Skills，保留组装插槽）。',
        'target_vendor': target[0],
        'target_harness': target[1],
        'third_party_extracted': True,
    }]
    if skills_sec:
        records.append({
            'category': 'system-prompts',
            'name': f'skills-catalog-{slugify(stem)}',
            'rel_path': f'layers/skills-catalog-{slugify(stem)}.md',
            'text': skills_sec.rstrip() + '\n',
            'source_path': path,
            'description': 'Claude Code 运行时注入的 `## Skills` 目录列表快照。',
            'target_vendor': target[0],
            'target_harness': target[1],
        })
    if agents_sec:
        records.append({
            'category': 'system-prompts',
            'name': f'agents-index-{slugify(stem)}',
            'rel_path': f'layers/agents-index-{slugify(stem)}.md',
            'text': agents_sec.rstrip() + '\n',
            'source_path': path,
            'description': 'Claude Code 运行时注入的 `## Agents` 索引条目快照。',
            'target_vendor': target[0],
            'target_harness': target[1],
        })

    mcp_server_chunks: dict[str, list[str]] = defaultdict(list)
    if mcp_sec:
        h3s = list(re.finditer(r'(?m)^### ([^\n]+)$', mcp_sec))
        for i, h3 in enumerate(h3s):
            srv = h3[1].strip()
            end = h3s[i + 1].start() if i + 1 < len(h3s) else len(mcp_sec)
            mcp_server_chunks[srv].append(mcp_sec[h3.start():end].strip())

    tool_specs: list[ToolSpecIR] = []
    if tools_section:
        preamble, parsed_tools, mcp_tools = _split_h2_tools(tools_section, 'claude-code', target, path)
        tool_specs.extend(parsed_tools)
        for srv, pairs in mcp_tools.items():
            for tname, tblock in pairs:
                mcp_server_chunks[srv].append(f'#### `{tname}`\n\n{tblock}')
        if preamble:
            mcp_server_chunks['__protocol__'].append(preamble)

    return records, tool_specs, mcp_server_chunks


def _split_monolithic_generic(
    path: str,
    text: str,
    target: tuple[str, str],
    harness: str,
    sys_rel: str,
    tools_heading_re: str = r'^# Tools\s*$',
    mcp_heading_re: str | None = None,
) -> tuple[list[dict], list[ToolSpecIR], list[dict]]:
    """Shared splitter for Claude Design, Antigravity, GLM ZCode Desktop, Grok Bot, Muse Code."""
    body = text.strip()
    tool_specs: list[ToolSpecIR] = []
    mcp_records: list[dict] = []

    if mcp_heading_re:
        body, mcp_sec = _replace_section(body, mcp_heading_re, (r'^# Tools\s*$', r'^## Invoking Subagents'), '<!-- slot: mcp_instructions -->')
        if mcp_sec:
            mcp_records.append({
                'category': 'mcp',
                'name': f'mcp-{slugify(PurePosixPath(path).stem)}',
                'rel_path': f'servers/{slugify(PurePosixPath(path).stem)}.md',
                'text': mcp_sec + '\n',
                'source_path': path,
                'description': f'{harness} snapshot MCP server instruction section.',
                'target_vendor': target[0],
                'target_harness': target[1],
            })

    body, tools_sec = _replace_section(body, tools_heading_re, (), '<!-- slot: tools -->')
    if tools_sec:
        _, parsed_tools, mcp_tools = _split_h2_tools(tools_sec, harness, target, path)
        tool_specs.extend(parsed_tools)
        for srv, pairs in mcp_tools.items():
            mcp_text = '\n\n'.join(f'### `{n}`\n\n{b}' for n, b in pairs)
            mcp_records.append({
                'category': 'mcp',
                'name': f'mcp-{slugify(srv)}',
                'rel_path': f'servers/{slugify(srv)}.md',
                'text': f'# MCP Server: `{srv}`\n\n{mcp_text}\n',
                'source_path': path,
                'description': f'{harness} MCP server `{srv}` tool definitions.',
                'target_vendor': target[0],
                'target_harness': target[1],
            })

    sys_rec = {
        'category': 'system-prompts',
        'name': slugify(PurePosixPath(sys_rel).stem),
        'rel_path': sys_rel,
        'text': body.rstrip() + '\n',
        'source_path': path,
        'description': f'{harness} 第三方快照系统提示词（已分离工具定义）。',
        'target_vendor': target[0],
        'target_harness': target[1],
    }
    return [sys_rec], tool_specs, mcp_records


def _extract_system_prompts_leaks(read_blob: Reader, paths: list[str]) -> list[dict]:
    records: list[dict] = []
    all_tool_specs: list[ToolSpecIR] = []
    cc_mcp: dict[str, list[tuple[str, str]]] = defaultdict(list)

    for path in sorted(paths):
        p = PurePosixPath(path)
        name = p.name
        if not name.endswith('.md'):
            continue
        if name.lower().startswith(('readme', 'license', 'notice', 'changelog', 'credits')) or len(p.parts) < 2:
            continue
        # Subagents & skills & artifact-types/Perplexity skills are handled by subagents.py & skills.py
        if '/skills/' in path or '/agents/' in path or p.parts[:2] == ('Anthropic', 'artifact-types'):
            continue
        if path.startswith('Cursor/cloud-agents/subagent-'):
            continue

        text = read_utf8(read_blob, path)
        if not text.strip():
            continue

        parts = p.parts
        # 1. Anthropic / claude-code
        if parts[:2] == ('Anthropic', 'claude-code'):
            target = ('Anthropic', 'claude-code')
            if len(parts) == 3:
                recs, tspecs, mcp_map = _split_claude_code_snapshot(path, text)
                records.extend(recs)
                all_tool_specs.extend(tspecs)
                for srv, chunks in mcp_map.items():
                    for c in chunks:
                        cc_mcp[srv].append((path, c))
            elif parts[2] == 'output-styles':
                records.append({
                    'category': 'system-prompts',
                    'name': f'output-style-{slugify(p.stem)}',
                    'rel_path': f'layers/output-style-{slugify(p.stem)}.md',
                    'text': text,
                    'source_path': path,
                    'description': 'Claude Code 输出风格（output-style）附加指令。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            elif parts[2] == 'prompts':
                records.append({
                    'category': 'other-prompts',
                    'name': slugify(p.stem),
                    'rel_path': f'{slugify(p.stem)}.md',
                    'text': text,
                    'source_path': path,
                    'description': 'Claude Code 独立功能/辅助模式提示词（compact/plan/btw/classifier 等）。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue

        # 2. Anthropic / claude-design
        if parts[:2] == ('Anthropic', 'claude-design'):
            recs, tspecs, mrec = _split_monolithic_generic(
                path, text, ('Anthropic', 'claude-design'), 'claude-design', f'{slugify(p.stem)}.md',
            )
            records.extend(recs); all_tool_specs.extend(tspecs); records.extend(mrec)
            continue

        # 3. Google / antigravity
        if parts[:2] == ('Google', 'antigravity'):
            target = ('Google', 'antigravity')
            if len(parts) == 3:
                recs, tspecs, mrec = _split_monolithic_generic(
                    path, text, target, 'antigravity', f'{slugify(p.stem)}.md',
                    mcp_heading_re=r'^# <serverName>\s*$',
                )
                records.extend(recs); all_tool_specs.extend(tspecs); records.extend(mrec)
            elif parts[2] == 'slash-commands':
                records.append({
                    'category': 'skills',
                    'name': f'slash-{slugify(p.stem)}',
                    'rel_path': f'slash-commands/{p.name}',
                    'text': text,
                    'source_path': path,
                    'description': 'Antigravity 内置 Slash Command 说明书。',
                    'asset_kind': 'skill-entry',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue

        # 4. Cursor
        if parts[0] == 'Cursor':
            target = ('Cursor', 'cursor')
            if path == 'Cursor/cursor.md':
                records.append({
                    'category': 'system-prompts', 'name': 'cursor', 'rel_path': 'cursor.md',
                    'text': text, 'source_path': path, 'description': 'Cursor 第三方系统提示词快照。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            else:
                records.append({
                    'category': 'system-prompts', 'name': slugify(p.stem),
                    'rel_path': f'layers/{slugify(p.stem)}.md', 'text': text, 'source_path': path,
                    'description': 'Cursor Cloud Agents 模块化系统层提示词。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue

        # 5. GLM -> Z.ai/glm-leaks
        if parts[0] == 'GLM':
            target = ('Z.ai', 'glm-leaks')
            body = text
            body, _ = _replace_section(body, r'^# Agents\s*$', (), '<!-- slot: subagents -->')
            body, _ = _replace_section(body, r'^# Skills\s*$', (r'^# Agents\s*$', r'^<!-- slot:'), '<!-- slot: skills_catalog -->')
            recs, tspecs, mrec = _split_monolithic_generic(
                path, body, target, 'glm-leaks', f'{slugify(p.stem)}.md',
            )
            records.extend(recs); all_tool_specs.extend(tspecs); records.extend(mrec)
            continue

        # 6. Meta / muse-agent (preserve privacy boundary: exclude MEMORY.md, USER.md, memory/*)
        if parts[:2] == ('Meta', 'muse-agent'):
            target = ('Meta', 'muse-agent')
            if len(parts) == 3 and name == 'system_prompt.md':
                rel = 'muse-agent.md'
            elif len(parts) == 3 and name in MUSE_AGENT_LAYERS - {'MEMORY.md', 'USER.md'}:
                rel = f'layers/{name}'
            elif len(parts) == 4 and parts[2] == 'docs':
                rel = f'layers/docs-{slugify(p.stem)}.md'
            else:
                continue
            records.append({
                'category': 'system-prompts', 'name': slugify(p.stem), 'rel_path': rel,
                'text': text, 'source_path': path, 'description': 'Meta Muse Agent 提示词及公开层级文档。',
                'target_vendor': target[0], 'target_harness': target[1],
            })
            continue

        # 7. Meta / muse-code
        if parts[:2] == ('Meta', 'muse-code'):
            target = ('Meta', 'muse-code')
            if re.fullmatch(r'muse-spark-[0-9.]+-muse-code\.md', name):
                recs, tspecs, mrec = _split_monolithic_generic(
                    path, text, target, 'muse-code', f'{slugify(p.stem)}.md',
                    tools_heading_re=r'^## muse\.',
                )
                records.extend(recs); all_tool_specs.extend(tspecs); records.extend(mrec)
            else:
                muse_slug = slugify('-'.join((*parts[2:-1], p.stem)))
                records.append({
                    'category': 'system-prompts', 'name': muse_slug,
                    'rel_path': f'layers/{muse_slug}.md', 'text': text,
                    'source_path': path, 'description': 'Meta Muse Code 模块化提示词/工作流片段。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue

        # 8. OpenAI / Codex & OpenAI / dots
        if parts[:2] == ('OpenAI', 'Codex'):
            target = ('OpenAI', 'codex-leaks')
            if len(parts) == 3:
                records.append({
                    'category': 'system-prompts', 'name': slugify(p.stem), 'rel_path': f'{slugify(p.stem)}.md',
                    'text': text, 'source_path': path, 'description': 'OpenAI Codex 模型提示词快照。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            elif parts[2] == 'old':
                records.append({
                    'category': 'system-prompts', 'name': f'old-{slugify(p.stem)}', 'rel_path': f'layers/old-{slugify(p.stem)}.md',
                    'text': text, 'source_path': path, 'description': 'OpenAI Codex 历史模型快照。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue
        if parts[:2] == ('OpenAI', 'dots'):
            target = ('OpenAI', 'dots')
            records.append({
                'category': 'system-prompts', 'name': slugify(p.stem), 'rel_path': f'{slugify(p.stem)}.md',
                'text': text, 'source_path': path, 'description': 'OpenAI Dots 提示词快照。',
                'target_vendor': target[0], 'target_harness': target[1],
            })
            continue

        # 9. xAI / grok-bot
        if parts[:2] == ('xAI', 'grok-bot'):
            target = ('xAI', 'grok-bot')
            if name == 'grok-bot.md':
                body, sub_sec = _replace_section(text, r'^# 2\. Subagent and Variant Prompts\s*$', (r'^# 3\.', r'^# 4\.'), '<!-- slot: subagents -->')
                body, ctx_sec = _replace_section(body, r'^# 3\. Runtime-Injected Context\s*$', (r'^# 4\.',), '<!-- slot: runtime_context -->')
                recs, tspecs, mrec = _split_monolithic_generic(
                    path, body, target, 'grok-bot', 'grok-bot.md', tools_heading_re=r'^# 4\. Tools\s*$',
                )
                records.extend(recs); all_tool_specs.extend(tspecs); records.extend(mrec)
                if sub_sec:
                    records.append({
                        'category': 'subagents', 'name': 'grok-bot-variants-prompt',
                        'rel_path': 'grok-bot-variants/prompt.md', 'text': sub_sec + '\n',
                        'source_path': path, 'description': 'Grok Bot 子代理与变体提示词。',
                        'target_vendor': target[0], 'target_harness': target[1],
                    })
                    records.append({
                        'category': 'subagents', 'name': 'grok-bot-variants-tool-config',
                        'rel_path': 'grok-bot-variants/tool-config.md',
                        'text': '---\nagent: grok-bot-variants\nharness: grok-bot\nsource_path: ' + path + '\n---\n\n# `grok-bot-variants` 工具配置（Tool Config）\n\n- 详见 `prompt.md` 及 `tools/`。\n',
                        'source_path': path, 'description': 'Grok Bot 子代理与变体工具配置。',
                        'target_vendor': target[0], 'target_harness': target[1],
                    })
                if ctx_sec:
                    records.append({
                        'category': 'system-prompts', 'name': 'runtime-injected-context',
                        'rel_path': 'layers/runtime-injected-context.md', 'text': ctx_sec + '\n',
                        'source_path': path, 'description': 'Grok Bot 运行时注入上下文层。',
                        'target_vendor': target[0], 'target_harness': target[1],
                    })
            else:
                gb_slug = slugify('-'.join((*parts[2:-1], p.stem)))
                records.append({
                    'category': 'system-prompts', 'name': gb_slug,
                    'rel_path': f'layers/{gb_slug}.md', 'text': text,
                    'source_path': path, 'description': 'Grok Bot 参考规范文件。',
                    'target_vendor': target[0], 'target_harness': target[1],
                })
            continue

        # 10. Remaining standalone model comparison snapshots -> asgeirtj/system-prompts-leaks
        slug_name = slugify('-'.join((*parts[:-1], p.stem)))
        if 'tools' in parts or name.startswith(('tool-', 'tool_')):
            cat = 'tools'
            rel_out = f'{slug_name}.md'
        elif 'old' in [x.lower() for x in parts]:
            cat = 'system-prompts'
            rel_out = f'legacy/{slug_name}.md'
        else:
            cat = 'system-prompts'
            rel_out = f'{slug_name}.md'
        records.append({
            'category': cat,
            'name': slug_name,
            'rel_path': rel_out,
            'text': text,
            'source_path': path,
            'description': 'Third-party standalone prompt snapshot from `asgeirtj/system_prompts_leaks`.',
        })

    # Merge & emit Claude Code MCP server docs + protocol
    if cc_mcp:
        target = ('Anthropic', 'claude-code')
        proto_chunks = cc_mcp.pop('__protocol__', [])
        proto_lines = ['# Claude Code MCP & Tool Invocation Protocol', '']
        if proto_chunks:
            proto_lines.extend(['## Tool Calling Syntax & Deferred Loading', '', proto_chunks[0][1], ''])
        proto_lines.extend(['## Observed Built-in / Connector MCP Servers', ''])
        for srv, items in sorted(cc_mcp.items()):
            proto_lines.append(f'- `{srv}` (`mcp/servers/{slugify(srv)}.md`)')
            # Deduplicate identical instructions/tool schemas across models keeping first source path
            seen_chunks: dict[str, list[str]] = defaultdict(list)
            src_paths: list[str] = []
            for sp, chunk in items:
                seen_chunks[chunk].append(PurePosixPath(sp).stem)
                if sp not in src_paths:
                    src_paths.append(sp)
            srv_lines = [f'# MCP Server: `{srv}`', '']
            for chunk in seen_chunks:
                srv_lines.extend([chunk, ''])
            records.append({
                'category': 'mcp',
                'name': f'mcp-server-{slugify(srv)}',
                'rel_path': f'servers/{slugify(srv)}.md',
                'text': '\n'.join(srv_lines).rstrip() + '\n',
                'source_path': src_paths[0],
                'evidence_paths': src_paths,
                'description': f'MCP Server `{srv}` 指令与 `mcp__{srv}__*` 工具定义（按跨模型快照去重合并）。',
                'target_vendor': target[0],
                'target_harness': target[1],
            })
        first_src = proto_chunks[0][0] if proto_chunks else next(iter(cc_mcp.values()))[0][0]
        records.append({
            'category': 'mcp',
            'name': 'mcp-protocol',
            'rel_path': 'protocol.md',
            'text': '\n'.join(proto_lines).rstrip() + '\n',
            'source_path': first_src,
            'description': 'Claude Code MCP 协议与 ToolSearch 延迟加载/调用语法说明。',
            'target_vendor': target[0],
            'target_harness': target[1],
        })

    for spec in _merge_tool_specs(all_tool_specs):
        records.append(_ir_to_record(spec))
    return records


def _extract_piebald_systems(read_blob: Reader, paths: list[str]) -> list[dict]:
    """Split PiebaldAI strings into per-fragment files and internal utility helpers instead of merging into one megadoc."""
    records: list[dict] = []
    for path in sorted(paths):
        if not path.startswith('system-prompts/'):
            continue
        fname = PurePosixPath(path).name
        if fname in PIEBALD_CORE_SUBAGENTS or fname.startswith(('tool-description-', 'tool-parameter-', 'skill-')):
            continue
        text = read_utf8(read_blob, path)
        if not text.strip():
            continue
        if fname.startswith('system-prompt-'):
            slug = slugify(PurePosixPath(path).stem.removeprefix('system-prompt-'))
            records.append({
                'category': 'system-prompts',
                'name': f'frag-{slug}',
                'rel_path': f'fragments/{slug}.md',
                'text': text,
                'source_path': path,
                'description': 'PiebaldAI 提取的 Claude Code 独立系统提示词片段。',
            })
        elif fname.startswith('system-reminder-'):
            slug = slugify(PurePosixPath(path).stem.removeprefix('system-reminder-'))
            records.append({
                'category': 'system-prompts',
                'name': f'rem-{slug}',
                'rel_path': f'reminders/{slug}.md',
                'text': text,
                'source_path': path,
                'description': 'PiebaldAI 提取的 Claude Code 运行时条件 system-reminder 片段。',
            })
        elif fname.startswith('agent-prompt-'):
            slug = slugify(PurePosixPath(path).stem.removeprefix('agent-prompt-'))
            records.append({
                'category': 'other-prompts',
                'name': f'internal-{slug}',
                'rel_path': f'internal-agents/{slug}.md',
                'text': text,
                'source_path': path,
                'description': 'Claude Code 内部辅助 agent / classifier / command prompt 片段。',
            })
        elif fname.startswith('data-'):
            slug = slugify(PurePosixPath(path).stem.removeprefix('data-'))
            records.append({
                'category': 'other-prompts',
                'name': f'data-{slug}',
                'rel_path': f'data/{slug}.md',
                'text': text,
                'source_path': path,
                'description': 'PiebaldAI 提取的 Claude Code 配置/数据结构说明文本。',
            })
    return records


def extract_leaks_and_piebald(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    if source_id == 'system-prompts-leaks':
        return _extract_system_prompts_leaks(read_blob, paths)
    if source_id == 'claude-code-system-prompts':
        return _extract_piebald_systems(read_blob, paths)
    return []
