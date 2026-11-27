"""Tests for the Markdown output boundary and required upstream scenarios."""

import unittest

from prompt_archive.markdown_b import extract


class MarkdownExtractorTests(unittest.TestCase):
    def test_required_scenarios_cannot_be_omitted(self):
        for source_id, expected in (('qwen-code', 4), ('deepseek-harness', 2)):
            with self.subTest(source_id=source_id):
                with self.assertRaisesRegex(ValueError, f'{source_id}: expected {expected} .*found 0'):
                    extract(source_id, {}.get, [])

    def test_emits_mimo_templates_and_skill_markdown_without_source_code(self):
        files = {
            'packages/cli/src/session/prompt/default.txt': b'Help the user.\n',
            'packages/cli/src/session/system.ts': b'const prompt = compute();\n',
            'packages/cli/src/tool/bash.txt': b'Run a shell command.\n',
            'packages/cli/src/tool/bash.ts': b'const shell = internalApi();\n',
            'packages/cli/src/skill/builtin/.bundle/example/SKILL.md': b'# Example skill\n',
            'packages/cli/src/skill/builtin/.bundle/example/script.ts': b'runImplementation();\n',
        }

        entries = extract('mimo-code', files.get, list(files))

        self.assertEqual(
            {entry['category']: entry['text'] for entry in entries},
            {'system-prompts': 'Help the user.\n', 'tools': 'Run a shell command.\n',
             'skills': '# Example skill\n'},
        )
        self.assertTrue(all(not entry['source_path'].endswith('.ts') for entry in entries))

    def test_extracts_grok_tool_literal_without_surrounding_rust(self):
        path = 'crates/codegen/xai-grok-tools/src/implementations/example/mod.rs'
        files = {path: (
            b'fn description_template(&self) -> &str {\n'
            b'    r#"Read a file before editing."#\n'
            b'}\n'
            b'fn execute() { implementation(); }\n'
        )}

        [entry] = extract('grok-build', files.get, list(files))

        self.assertEqual(entry['category'], 'tools')
        self.assertEqual(entry['source_path'], path)
        self.assertEqual(entry['text'], 'Read a file before editing.')
