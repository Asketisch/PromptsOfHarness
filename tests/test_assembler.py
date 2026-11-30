"""Tests for per-harness `assembly.md` generation and dynamic CLI preview `assembler`."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from prompt_archive import __main__ as cli
from prompt_archive.assembler import assemble_prompt, format_assembled_text
from prompt_archive.assembly import render_assembly_doc


class AssemblerTests(unittest.TestCase):
    def test_render_assembly_and_assemble_claude_code_slots_and_codex_role(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp)
            # 1. Build a Claude Code harness archive directory with slots
            cc_dir = archive / 'Anthropic' / 'claude-code'
            (cc_dir / 'system-prompts').mkdir(parents=True)
            (cc_dir / 'tools').mkdir()
            (cc_dir / 'subagents' / 'explore').mkdir(parents=True)
            (cc_dir / 'mcp' / 'servers').mkdir(parents=True)
            (cc_dir / 'skills' / 'docx' / 'scripts').mkdir(parents=True)

            asm = render_assembly_doc(
                'claude-code', 'Anthropic', 'third-party',
                'https://github.com/asgeirtj/system_prompts_leaks', 'abc1234567890',
                {'Anthropic/claude-code/claude-code-opus-5.5.md'},
                [{'category': 'system-prompts', 'source_path': 'Anthropic/claude-code/claude-code-opus-5.5.md'}],
            )
            (cc_dir / 'assembly.md').write_text(asm['text'], encoding='utf-8')
            (cc_dir / 'system-prompts' / 'opus-5.5.md').write_text(
                'Base prompt.\n\n<!-- slot: subagents -->\n\n<!-- slot: mcp_instructions -->\n\n'
                '<!-- slot: skills_catalog -->\n\n<!-- slot: tools -->\n',
                encoding='utf-8',
            )
            (cc_dir / 'tools' / 'read.md').write_text('# `Read`\n\nRead files.\n', encoding='utf-8')
            (cc_dir / 'tools' / 'write.md').write_text('# `Write`\n\nWrite files.\n', encoding='utf-8')
            (cc_dir / 'subagents' / 'explore' / 'prompt.md').write_text(
                '# `Explore`\n\n## Trigger / When to Use\n\nFast search.\n\n## System Prompt\n\nRead-only.\n',
                encoding='utf-8',
            )
            (cc_dir / 'subagents' / 'explore' / 'tool-config.md').write_text(
                '| Allowed Tools | `Read`, `Grep` |\n', encoding='utf-8',
            )
            (cc_dir / 'mcp' / 'servers' / 'claude-in-chrome.md').write_text('### claude-in-chrome\nChrome MCP.\n', encoding='utf-8')
            (cc_dir / 'skills' / 'docx' / 'SKILL.md').write_text('---\nname: docx\ndescription: Word docs\n---\n', encoding='utf-8')
            (cc_dir / 'skills' / 'docx' / 'scripts' / 'pack.py').write_text('print(1)\n', encoding='utf-8')

            assembled = assemble_prompt(
                archive, 'Anthropic/claude-code',
                model='opus-5.5', tools=['read'], subagents=['explore'], skills=['docx'], mcp=['claude-in-chrome'],
            )
            msg = assembled['messages'][0]['content']
            self.assertEqual(assembled['message_role'], 'system')
            self.assertEqual(assembled['tool_names'], ['read'])
            self.assertIn('Fast search.', msg)
            self.assertIn('Chrome MCP.', msg)
            self.assertIn('pack.py', msg)
            self.assertIn('# `Read`', msg)
            self.assertNotIn('# `Write`', msg)

            # 2. Check Codex `developer` role and CLI `--json` invocation
            cx_dir = archive / 'OpenAI' / 'codex'
            (cx_dir / 'system-prompts').mkdir(parents=True)
            (cx_dir / 'tools').mkdir()
            cx_asm = render_assembly_doc(
                'codex', 'OpenAI', 'official',
                'https://github.com/openai/codex', 'def1234567890',
                {'codex-rs/core/src/session/mod.rs'},
                [{'category': 'system-prompts', 'source_path': 'codex-rs/models-manager/models.json'}],
            )
            (cx_dir / 'assembly.md').write_text(cx_asm['text'], encoding='utf-8')
            (cx_dir / 'system-prompts' / 'gpt-6.2-sol.md').write_text('Codex developer base.\n', encoding='utf-8')
            (cx_dir / 'tools' / 'exec_command.md').write_text('# `exec_command`\n\nRun shell.\n', encoding='utf-8')

            out = StringIO()
            with redirect_stdout(out):
                code = cli.main([
                    'assemble', '--archive', str(archive),
                    '--harness', 'OpenAI/codex', '--model', 'gpt-6.2-sol', '--json',
                ])
            self.assertEqual(code, 0)
            payload = json.loads(out.getvalue())
            self.assertEqual(payload['message_role'], 'developer')
            self.assertEqual(payload['tool_names'], ['exec_command'])
            self.assertEqual(payload['side_channels'][0]['slot'], 'tools')
            rendered = format_assembled_text(payload)
            self.assertIn('role: developer', rendered)
            self.assertIn('`exec_command`', rendered)
