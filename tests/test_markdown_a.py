import unittest
from unittest.mock import patch

from prompt_archive import markdown_a


class MarkdownExtractionTests(unittest.TestCase):
    def test_codex_rust_tool_emits_description_without_source(self):
        path = markdown_a.RUST_TOOLS + 'example_spec.rs'
        source = b'''fn get_spec() -> ToolSpec {
        name: "example_tool".to_string(),
        description: r#"Explain an example.

- With Markdown.
"#.to_string(),
        strict: false,
}'''
        results = markdown_a.codex_tools({path: source}.get, [path])
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['category'], 'tools')
        self.assertEqual(results[0]['source_path'], path)
        self.assertEqual(results[0]['text'], 'Explain an example.\n\n- With Markdown.\n')

    def test_zcode_string_and_joined_literals_emit_only_model_text(self):
        path = markdown_a.ZCODE + 'context/dynamic-sections.ts'
        tool_path = markdown_a.ZCODE + 'tool/handlers/write.ts'
        blobs = {
            path: b'''const COMMUNICATION_PROMPT = "Keep it short.";
const CONTEXT_MANAGEMENT_PROMPT = ["# Context", "Stay on task.",].join("\\n");
const ACTION_CAUTION_PROMPT = `Unresolved ${runtimeValue}`;
export function compose() { return COMMUNICATION_PROMPT; }''',
            tool_path: b'''const WRITE_PROVIDER_DESCRIPTION = ["Write a file.", "", "Overwrite only with approval.",].join("\\n") + "\\n";''',
        }
        results = markdown_a.extract('zcode', blobs.get, list(blobs))
        self.assertEqual([item['text'] for item in results], [
            'Keep it short.', '# Context\nStay on task.',
            'Write a file.\n\nOverwrite only with approval.\n',
        ])
        self.assertEqual([item['source_path'] for item in results], [path, path, tool_path])

    def test_gemini_extracts_multiline_tool_description_without_snapshot_scaffolding(self):
        path = markdown_a.GEMINI_TOOL_SNAPSHOTS
        source = (
            'exports[`coreTools snapshots for specific models > Model: gemini-2.5-pro'
            ' > snapshot for tool: sample_tool 1`] = `\n{\n'
            '  "description": "Try "sample" now.\nUse \\`argument\\`.",\n'
            '  "name": "sample_tool",\n}\n`;\n'
        )
        result, = markdown_a.gemini_tools({path: source.encode()}.get)
        self.assertEqual(result['text'], 'Try "sample" now.\nUse `argument`.')
        self.assertEqual(result['source_path'], path)
        self.assertEqual(result['model'], 'gemini-2.5-pro')

    def test_kimi_preserves_markdown_prompt_and_skill_frontmatter(self):
        template = markdown_a.KIMI + 'app/agentProfileCatalog/system.md'
        tool = markdown_a.KIMI + 'agent/tools/example/example.md'
        skill = markdown_a.KIMI + 'features/skill/catalog/builtin/example/SKILL.md'
        implementation = markdown_a.KIMI + 'app/agentProfileCatalog/profile-shared.ts'
        blobs = {
            template: b'# Work with ${product_name}\n',
            tool: b'Use the example tool.\n',
            skill: b'---\nname: example\n---\n# Use the skill\n',
            implementation: b'function implementation() {}',
        }
        results = {item['category']: item for item in markdown_a.extract('kimi-code', blobs.get, list(blobs))}
        self.assertEqual(results['system-prompts']['text'], '# Work with ${product_name}\n')
        self.assertEqual(results['tools']['text'], 'Use the example tool.\n')
        self.assertEqual(results['skills']['text'], '---\nname: example\n---\n# Use the skill\n')
        self.assertEqual(results['skills']['source_path'], skill)
        self.assertNotIn(implementation, [item['source_path'] for item in results.values()])

    def test_required_full_scenario_errors_are_propagated(self):
        for source, adapter in (
            ('codex', 'codex_base_instruction_scenarios'),
            ('gemini-cli', 'gemini_system_instruction_scenarios'),
        ):
            with self.subTest(source=source), patch.object(
                markdown_a, adapter, side_effect=ValueError('reviewed evidence lost'),
            ):
                with self.assertRaisesRegex(ValueError, 'reviewed evidence lost'):
                    markdown_a.extract(source, {}.get, [])

    def test_complete_scenario_preserves_conditions_and_attribution(self):
        with patch.object(markdown_a, 'codex_base_instruction_scenarios', return_value=[{
            'id': 'scenario', 'model': 'example-1', 'role': 'developer',
            'scope': 'complete-model-base-message', 'source_path': 'catalog.json',
            'evidence_paths': ['renderer.rs'], 'assumptions': ['Restored context disabled.'],
            'limitations': ['Separate tool messages.'], 'content': b'Exact instructions.\n',
        }]):
            result, = markdown_a.extract('codex', {}.get, [])
        self.assertEqual(result['text'], 'Exact instructions.\n')
        self.assertEqual(result['model'], 'example-1')
        self.assertEqual(result['source_path'], 'catalog.json')
        self.assertIn('Restored context disabled.', result['description'])
        self.assertIn('renderer.rs', result['description'])
