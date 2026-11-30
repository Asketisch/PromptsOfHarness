"""Tests for splitting monolithic community leaks into independent harness archives."""

import unittest

from prompt_archive.leaks_splitter import extract_leaks_and_piebald


class LeaksSplitterTests(unittest.TestCase):
    def test_splits_claude_code_snapshot_into_slots_tools_mcp_and_skills_catalog(self):
        path = 'Anthropic/claude-code/claude-code-opus-5.5.md'
        snapshot = '''# System prompt

You are Claude Code.

## Agents

- [Explore](agents/Explore.md): Fast search agent. (Tools: Read, Grep)

## MCP Server Instructions

### claude-in-chrome

Load Chrome tools via ToolSearch.

## Skills

- [docx](skills/docx/SKILL.md): Edit Word files.

Today's date is 2026-11-20.

# Tools

## Read

Reads a file from disk.

```yaml
{
  "properties": {
    "file_path": {
      "description": "The absolute path",
      "type": "string"
    },
    "pages": {
      "description": "Page range (e.g., "1-5", "10").",
      "type": "string"
    }
  },
  "required": ["file_path"]
}
```

## mcp__claude-in-chrome__navigate

Navigate a browser tab.

```yaml
{
  "properties": { "url": { "type": "string", "description": "Destination URL" } },
  "required": ["url"]
}
```
'''
        recs = extract_leaks_and_piebald('system-prompts-leaks', {path: snapshot.encode()}.get, [path])
        by_key = {(r['category'], r['rel_path']): r for r in recs}

        sys_rec = by_key[('system-prompts', 'opus-5.5.md')]
        self.assertEqual(sys_rec['target_vendor'], 'Anthropic')
        self.assertEqual(sys_rec['target_harness'], 'claude-code')
        self.assertIn('<!-- slot: subagents -->', sys_rec['text'])
        self.assertIn('<!-- slot: mcp_instructions -->', sys_rec['text'])
        self.assertIn('<!-- slot: skills_catalog -->', sys_rec['text'])
        self.assertIn('<!-- slot: tools -->', sys_rec['text'])
        self.assertNotIn('## Read', sys_rec['text'])
        self.assertNotIn('### claude-in-chrome', sys_rec['text'])

        read_tool = by_key[('tools', 'read.md')]
        self.assertIn('| `file_path` | `string` | Yes |', read_tool['text'])
        self.assertIn('| `pages` | `string` | No |', read_tool['text'])

        self.assertNotIn(('tools', 'mcp-claude-in-chrome-navigate.md'), by_key)
        chrome_mcp = by_key[('mcp', 'servers/claude-in-chrome.md')]
        self.assertIn('### claude-in-chrome', chrome_mcp['text'])
        self.assertIn('`mcp__claude-in-chrome__navigate`', chrome_mcp['text'])
        self.assertIn(('mcp', 'protocol.md'), by_key)

    def test_excludes_private_muse_user_and_memory_files_while_splitting_other_harnesses(self):
        blobs = {
            'Meta/muse-agent/system_prompt.md': b'You are Muse.\n',
            'Meta/muse-agent/SOUL.md': b'Persona rules.\n',
            'Meta/muse-agent/USER.md': b'- Name: Private\n',
            'Meta/muse-agent/MEMORY.md': b'Private facts.\n',
            'Google/antigravity/antigravity-cli.md': b'# System Instruction\n\nHelp.\n\n# Tools\n\n## read_file\n\nRead file.\n',
            'xAI/grok-bot/grok-bot.md': b'# 1. System Prompt\n\nHi.\n\n# 4. Tools\n\n## 4.1 Task\n\nRun task.\n',
        }
        recs = extract_leaks_and_piebald('system-prompts-leaks', blobs.get, sorted(blobs))
        sources = {r['source_path'] for r in recs}
        self.assertIn('Meta/muse-agent/system_prompt.md', sources)
        self.assertIn('Meta/muse-agent/SOUL.md', sources)
        self.assertNotIn('Meta/muse-agent/USER.md', sources)
        self.assertNotIn('Meta/muse-agent/MEMORY.md', sources)
        self.assertTrue(any(r['target_harness'] == 'antigravity' and r['rel_path'] == 'read_file.md' for r in recs))
        self.assertTrue(any(r['target_harness'] == 'grok-bot' and r['rel_path'] == 'task.md' for r in recs))

    def test_deprecated_piebald_adapter_returns_empty(self):
        blobs = {
            'system-prompts/system-prompt-core.md': b'Core instructions.\n',
        }
        self.assertEqual(extract_leaks_and_piebald('claude-code-system-prompts', blobs.get, sorted(blobs)), [])

    def test_routes_official_vendors_excludes_cursor_misc_and_merges_claude_code(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from prompt_archive.__main__ import _merge_harness_bundles, _materialize_bundle
        from prompt_archive.tool_schema import ToolSpecIR, _ir_to_record

        blobs = {
            'Cursor/cursor.md': b'Cursor prompt.\n',
            'Cursor/cloud-agents/context.md': b'Cursor cloud.\n',
            'Misc/zed.md': b'Zed prompt.\n',
            'Anthropic/claude-opus-5.5.md': b'Claude chat.\n',
            'Anthropic/tools/bash-tool.md': b'Run bash.\n\n```json\n{"name":"bash","parameters":{"properties":{"command":{"type":"string"}},"required":["command"]}}\n```\n',
            'Google/gemini-3.5-flash.md': b'Gemini.\n',
            'OpenAI/gpt-5.5-api.md': b'GPT.\n',
            'Meta/muse-spark-1.0-web.md': b'Muse web.\n',
            'xAI/grok-4.md': b'Grok.\n',
        }
        recs = extract_leaks_and_piebald('system-prompts-leaks', blobs.get, sorted(blobs))
        targets = {(r.get('target_vendor'), r.get('target_harness')) for r in recs}
        self.assertNotIn(('Cursor', 'cursor'), targets)
        self.assertNotIn(('asgeirtj', 'system-prompts-leaks'), targets)
        self.assertTrue({('Anthropic', 'claude'), ('Google', 'gemini'), ('OpenAI', 'chatgpt'), ('Meta', 'muse-web'), ('xAI', 'grok')} <= targets)

        # Verify cross-source bundle merging combines colliding tool IRs and subagents under Anthropic/claude-code
        b1 = {
            'tv': 'Anthropic', 'th': 'claude-code', 'source_id': 'system-prompts-leaks',
            'repo': 'https://github.com/asgeirtj/system_prompts_leaks', 'kind': 'third-party',
            'license': 'CC0-1.0', 'commit': '111111111111', 'branch': 'main', 'checked_out_branch': 'main',
            'notes': [], 'rules': [], 'unclassified_candidates': [],
            'present_files': {'Anthropic/claude-code/claude-code-opus-5.5.md'},
            'records': [
                {
                    **_ir_to_record(ToolSpecIR(
                        tool='Bash', harness='claude-code',
                        source_path='Anthropic/claude-code/claude-code-opus-5.5.md',
                        description_sections=[('opus-5.5', 'Primary bash desc.')],
                        target=('Anthropic', 'claude-code'),
                    )),
                    '_repo': 'https://github.com/asgeirtj/system_prompts_leaks',
                    '_commit': '111111111111', '_source_id': 'system-prompts-leaks',
                },
                {
                    'category': 'subagents', 'name': 'explore-prompt', 'rel_path': 'explore/prompt.md',
                    'text': '# `Explore`\n\n## System Prompt\n\nOfficial explore.\n',
                    'source_path': 'Anthropic/claude-code/agents/explore.md',
                    '_repo': 'https://github.com/asgeirtj/system_prompts_leaks',
                    '_commit': '111111111111', '_source_id': 'system-prompts-leaks',
                },
            ],
        }
        b2 = {
            'tv': 'Anthropic', 'th': 'claude-code', 'source_id': 'claude-code-npm',
            'repo': 'https://github.com/anthropics/claude-code', 'kind': 'third-party',
            'license': 'Proprietary', 'commit': 'npm-2.1.332-9d0558c9bd8d', 'branch': 'v2.1.332', 'checked_out_branch': 'npm:@anthropic-ai/claude-code@2.1.332',
            'notes': [], 'rules': [], 'unclassified_candidates': [],
            'present_files': {'package/sdk-tools.d.ts', 'package/claude'},
            'records': [
                {
                    **_ir_to_record(ToolSpecIR(
                        tool='bash', harness='claude-code',
                        source_path='package/sdk-tools.d.ts',
                        output_contract='structured-output-schema',
                        raw_output_schema='export interface BashOutput { stdout: string; }',
                        raw_output_lang='ts',
                        description_sections=[('sdk-tools.d.ts', 'Official npm Bash schema.')],
                        target=('Anthropic', 'claude-code'),
                    )),
                    '_repo': 'https://github.com/anthropics/claude-code',
                    '_commit': 'npm-2.1.332-9d0558c9bd8d', '_source_id': 'claude-code-npm',
                },
                {
                    'category': 'subagents', 'name': 'explore-prompt', 'rel_path': 'explore/prompt.md',
                    'text': '# `explore`\n\n## System Prompt\n\nOfficial npm explore extract.\n',
                    'source_path': 'package/claude',
                    '_repo': 'https://github.com/anthropics/claude-code',
                    '_commit': 'npm-2.1.332-9d0558c9bd8d', '_source_id': 'claude-code-npm',
                },
            ],
        }
        merged = _merge_harness_bundles([b1, b2])
        self.assertEqual(len(merged), 1)
        with TemporaryDirectory() as tmp:
            res = _materialize_bundle(merged[0], Path(tmp))
            bash_txt = (Path(tmp) / 'Anthropic/claude-code/tools/bash.md').read_text(encoding='utf-8')
            exp_txt = (Path(tmp) / 'Anthropic/claude-code/subagents/explore/prompt.md').read_text(encoding='utf-8')
            self.assertIn('Primary bash desc.', bash_txt)
            self.assertIn('Official npm Bash schema.', bash_txt)
            self.assertIn('export interface BashOutput', bash_txt)
            self.assertIn('Official explore.', exp_txt)
            self.assertIn('Official npm explore extract.', exp_txt)
            self.assertEqual(res['extra_sources'][0]['id'], 'claude-code-npm')
