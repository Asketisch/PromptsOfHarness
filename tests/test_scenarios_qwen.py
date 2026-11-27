"""Tests for the restricted Qwen core-snapshot extractor."""

import unittest

from prompt_archive.scenarios_qwen import (
    BUILDER, CASES, CLIENT, SNAPSHOT, TEST, qwen_base_prompt_scenarios,
)


def fixture_blobs():
    snapshot = '// Vitest Snapshot v1, synthetic\n'
    base_suite, model_suite = CASES[0][2], CASES[1][2]
    tests = (
        f"describe('{base_suite}', () => {{\n"
        "  beforeEach(() => resetPromptEnv());\n"
        "  vi.stubEnv('SANDBOX', undefined);\n"
        "  expect(prompt).toMatchSnapshot();\n"
        f"  it('{CASES[0][3]}', () => {{\n"
        "    expectBasePrompt(unsandboxed(), '# Core');\n"
        "  });\n"
        "});\n"
        f"describe('{model_suite}', () => {{\n"
        "  vi.stubEnv('SANDBOX', undefined);\n"
        "  vi.mocked(isGitRepository).mockReturnValue(false);\n"
        "  return getCoreSystemPrompt(memory, model);\n"
    )
    for _, model, suite, name in CASES:
        snapshot += f'\nexports[`{suite} > {name} 1`] = `\n"Example \\`quoted\\` with \"inline quotes\"."\n`;\n'
        if model is not None:
            tests += (
                f"  it('{name}', () => {{\n"
                f"    const prompt = modelPrompt('{model}');\n"
                "    expect(prompt).toMatchSnapshot();\n"
                "  });\n"
            )
    return {
        SNAPSHOT: snapshot.encode(),
        TEST: (tests + '});\n').encode(),
        BUILDER: b"export function getCoreSystemPrompt(interactionMode: SystemPromptInteractionMode = 'interactive') {}",
        CLIENT: b'autoMemory: this.config.getAutoMemoryPrompt()',
    }


class QwenScenarioTests(unittest.TestCase):
    def test_decodes_vitest_wrapper_and_preserves_internal_quotes(self):
        outputs = qwen_base_prompt_scenarios(fixture_blobs().get)

        self.assertEqual([row['model'] for row in outputs], [
            None, 'qwen3-coder-7b', 'qwen-vl-max', 'unsloth/gemma-4-26B-A4B-it-qat',
        ])
        for row in outputs:
            self.assertEqual(row['content'], b'Example `quoted` with "inline quotes".')
            self.assertEqual(row['scope'], 'core-base-prompt-only')
            self.assertEqual(row['classification'], 'upstream-base-prompt-test-fixture')

    def test_unknown_escapes_and_interpolation_are_rejected(self):
        for replacement in (rb'bad\n', b'${untrusted}', b'raw ` tick'):
            with self.subTest(replacement=replacement):
                blobs = fixture_blobs()
                blobs[SNAPSHOT] = blobs[SNAPSHOT].replace(b'Example', replacement, 1)
                self.assertEqual(len(qwen_base_prompt_scenarios(blobs.get)), 3)

    def test_requires_exactly_one_assignment(self):
        blobs = fixture_blobs()
        assignment = blobs[SNAPSHOT].split(b'\n\n', 2)[1]
        blobs[SNAPSHOT] += b'\n' + assignment + b'\n'

        self.assertEqual(len(qwen_base_prompt_scenarios(blobs.get)), 3)

    def test_requires_corresponding_unit_call(self):
        blobs = fixture_blobs()
        blobs[TEST] = blobs[TEST].replace(b"modelPrompt('qwen-vl-max')", b"modelPrompt('qwen-vl-plus')")

        models = [row['model'] for row in qwen_base_prompt_scenarios(blobs.get)]
        self.assertNotIn('qwen-vl-max', models)
        self.assertEqual(len(models), 3)

    def test_missing_builder_or_runtime_layer_evidence_is_rejected(self):
        for path in (BUILDER, CLIENT):
            with self.subTest(path=path):
                blobs = fixture_blobs()
                del blobs[path]
                self.assertEqual(qwen_base_prompt_scenarios(blobs.get), [])
