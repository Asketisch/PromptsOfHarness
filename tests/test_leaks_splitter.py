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

    def test_piebald_ai_keeps_fragments_separate_instead_of_one_megadoc(self):
        blobs = {
            'system-prompts/system-prompt-core.md': b'Core instructions.\n',
            'system-prompts/system-reminder-plan.md': b'Plan reminder.\n',
            'system-prompts/agent-prompt-explore.md': b'Owned by subagents module.\n',
            'system-prompts/agent-prompt-auto-mode-rule-reviewer.md': b'Internal classifier.\n',
        }
        recs = extract_leaks_and_piebald('claude-code-system-prompts', blobs.get, sorted(blobs))
        by_key = {(r['category'], r['rel_path']): r for r in recs}
        self.assertIn(('system-prompts', 'fragments/core.md'), by_key)
        self.assertIn(('system-prompts', 'reminders/plan.md'), by_key)
        self.assertIn(('other-prompts', 'internal-agents/auto-mode-rule-reviewer.md'), by_key)
        self.assertNotIn(('other-prompts', 'internal-agents/explore.md'), by_key)
