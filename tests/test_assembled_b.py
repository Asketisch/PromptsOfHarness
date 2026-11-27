"""Tests for ordered Qwen, DeepSeek, Grok and MiMo prompt assemblies."""

import unittest
from unittest.mock import patch

from prompt_archive.assembled_b import extract


class AssembledPromptTests(unittest.TestCase):
    def test_qwen_snapshot_and_runtime_layers_are_in_request_order(self):
        snapshot = {
            'id': 'qwen-base',
            'content': b'Reviewed prompt snapshot',
            'conditions': ['synthetic fixture'],
            'source_path': 'snapshot',
            'evidence_paths': [],
        }
        files = {
            'packages/core/src/core/client.ts': (
                b'const stableLayers = { base, mediaGuidance: buildOmniMediaGuidanceSection(this.config), '
                b'contextFiles: this.config.getUserMemory(), appendPrompt: this.config.getAppendSystemPrompt() } '
                b'return assembleSystemPrompt({ autoMemory: this.config.getAutoMemoryPrompt() })'
            ),
            'packages/core/src/core/prompts.ts': (
                b'export function assembleSystemPrompt() { layers.base + layers.mediaGuidance + '
                b'layers.contextFiles + layers.appendPrompt + layers.autoMemory }'
            ),
            'packages/core/src/omni/media-guidance.ts':
                b'return `# Media Delivery (Progressive Understanding)\nUse media.`;',
        }
        with patch('prompt_archive.assembled_b.qwen_base_prompt_scenarios', return_value=[snapshot] * 4):
            records = extract('qwen-code', files.get, list(files))

        text = records[0]['text']
        labels = ('Reviewed prompt snapshot', 'Use media.', '{{ contextFiles }}',
                  '{{ appendPrompt }}', '{{ autoMemory }}')
        indexes = [text.index(label) for label in labels]
        self.assertEqual(indexes, sorted(indexes))
        self.assertNotIn('export function', text)

    def test_deepseek_fixture_text_is_preserved_exactly(self):
        assembly = 'packages/core/system-prompt/src/index.ts'
        files = {assembly: (
            b'sections: [...transformed.sections].sort(comparePromptSections); '
            b'presentation.sections = [completeSection]; presentation.sections.map('
            b'interpolate(section, presentation.variables)); assembleSystemAdmission(state, sections)'
        )}
        fixture = {
            'content': b'\nRaw normalized text.\n\n', 'id': 'test', 'source_path': 'snapshot',
            'scenario': 'text-turn', 'composition': 'default', 'evidence_paths': [], 'model': 'test',
        }

        with patch('prompt_archive.assembled_b.deepseek_scenarios', return_value=[fixture] * 2):
            records = extract('deepseek-harness', files.get, list(files))

        self.assertEqual(records[0]['text'], fixture['content'].decode())

    def test_grok_preserves_template_branches_and_appends_body_slot(self):
        root = 'crates/codegen/xai-grok-agent'
        files = {
            f'{root}/src/prompt/context.rs': (
                b'pub fn render_with_renderer PromptMode::Extend => TemplateOverride::Custom(template) '
                b'TemplateOverride::Codex PromptAudience::Subagent let mut prompt = render(base)? '
                b'if let Some(body) = &self.prompt_body PromptMode::Full => render(self.prompt_body'
            ),
            f'{root}/templates/prompt.md': b'Main ${{ shell_path }}',
            f'{root}/templates/apply_patch_prompt.md': b'Use apply_patch.',
            f'{root}/templates/subagent_prompt.md': b'You are the subagent.',
        }

        main, codex, child = extract('grok-build', files.get, list(files))

        self.assertLess(main['text'].index('Main ${{ shell_path }}'), main['text'].index('{{ prompt_body }}'))
        self.assertIn('Use apply_patch.', codex['text'])
        self.assertIn('You are the subagent.', child['text'])

    def test_mimo_base_memory_transform_and_caller_tail_order(self):
        root = 'packages/cli/src/session'
        files = {
            f'{root}/system.ts':
                b'usesCodexMode(harness) ? PROMPT_GPT : PROMPT_DEFAULT; agent.prompt ? [agent.prompt] : provider',
            f'{root}/prompt.ts':
                b'sys.environment(model); instruction.system(); ...env; [] : instructions.content',
            f'{root}/llm.ts': (
                b'function buildMemoryInstructions() { `# Memory system\n'
                b'You have these files: ${files.join("\\n")}. Use their paths in tool calls.`, '
                b'const replaceAgent = check(); SystemPrompt.agent(input.agent, input.model, input.user.harness); '
                b'system.push(buildMemoryInstructions()); "experimental.chat.system.transform"; '
                b'system.push(...input.system); system.filter((x) => x).join("\\n\\n")'
            ),
            f'{root}/prompt/default.txt': b'Default agent',
            f'{root}/prompt/gpt.txt': b'Codex harness',
        }

        default, codex = extract('mimo-code', files.get, list(files))

        self.assertIn('Codex harness', codex['text'])
        text = default['text']
        labels = ('Default agent', '# Memory system', '{{ memoryFiles }}', 'system transform plugin hook',
                  '{{ environmentAndFormat }}', '{{ instructionFiles }}')
        indexes = [text.index(label) for label in labels]
        self.assertEqual(indexes, sorted(indexes))
        self.assertNotIn('function buildMemoryInstructions', text)

    def test_mimo_expands_memory_guidance_at_its_actual_position(self):
        root = 'packages/cli/src/session'
        files = {
            f'{root}/system.ts': b'usesCodexMode(harness) ? PROMPT_GPT : PROMPT_DEFAULT; agent.prompt ? [agent.prompt] : provider',
            f'{root}/prompt.ts': b'sys.environment(model); instruction.system(); ...env; [] : instructions.content',
            f'{root}/llm.ts': r'''function buildMemoryInstructions() {
  const files = [
    `- Project memory at \`${memoryFile}\` — project.`,
    ...(checkpointEnabled ? [
      `- Session checkpoint at \`${path.join(sessionMemoryDir, "checkpoint.md")}\` — checkpoint.`,
      `- Per-task progress at \`${path.join(sessionMemoryDir, "tasks", "<id>", "progress.md")}\` — task.`,
    ] : []),
    `- Global memory at \`${globalMemoryFile}\` — global.${checkpointEnabled ? ` Auto-injected into rebuild context under the "# Global memory" header when present.` : ""}`,
  ]

  const sections = [
    `# Memory system
${files.join("\n")}
use paths in tool calls.`,
    "The checkpoint writer is the sole curator of structured files.",
    `## When to edit MEMORY.md directly
Durable fact${checkpointEnabled ? ", before the next checkpoint" : ""}
`,
    `## Notes scratchpad
You may write memory file.`,
    `## What NOT to do
${[
  ...(checkpointEnabled ? ["- Don't edit checkpoint.md"] : []),
  "- Don't create extra files.",
  "- Don't ask before searching.",
].join("\n")}`,
    ...(checkpointEnabled ? [] : []),
  ]
  const replaceAgent = check(); SystemPrompt.agent(input.agent, input.model, input.user.harness);
  system.push(buildMemoryInstructions()); "experimental.chat.system.transform";
  system.push(...input.system); system.filter((x) => x).join("\n\n")
}'''.encode(),
            f'{root}/prompt/default.txt': b'Default', f'{root}/prompt/gpt.txt': b'Codex',
        }
        result = extract('mimo-code', files.get, list(files))[0]['text']
        labels = ['# Memory system', '- Project memory', '- Session checkpoint', '- Per-task progress',
                  '- Global memory', 'sole curator', '## When to edit MEMORY.md directly',
                  '## Notes scratchpad', '## What NOT to do']
        self.assertEqual([result.index(x) for x in labels], sorted(result.index(x) for x in labels))
        self.assertIn("- Don't ask before searching.", result)
        self.assertNotIn('{{ memoryEditingInstructions }}', result)

    def test_absent_assembly_evidence_fails(self):
        for source in ('qwen-code', 'deepseek-harness', 'grok-build', 'mimo-code'):
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError, 'Prompt assembly evidence changed'):
                    extract(source, {}.get, [])
