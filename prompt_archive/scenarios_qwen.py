"""Extract reviewed Qwen core-prompt unit snapshots without evaluating JavaScript."""

from __future__ import annotations

from collections.abc import Callable
import re


SNAPSHOT = 'packages/core/src/core/__snapshots__/prompts.test.ts.snap'
TEST = 'packages/core/src/core/prompts.test.ts'
BUILDER = 'packages/core/src/core/prompts.ts'
CLIENT = 'packages/core/src/core/client.ts'

CASES = (
    ('default', None, 'Core System Prompt (prompts.ts)',
     'should return the base prompt when no userMemory is provided'),
    ('qwen3-coder-7b', 'qwen3-coder-7b', 'Model-specific tool call formats',
     'should use XML format for qwen3-coder model'),
    ('qwen-vl-max', 'qwen-vl-max', 'Model-specific tool call formats',
     'should use JSON format for qwen-vl model'),
    ('gemma-4-26b-a4b-it-qat', 'unsloth/gemma-4-26B-A4B-it-qat',
     'Model-specific tool call formats', 'should use native Gemma 4 format for gemma4 models'),
)

# The reviewed snapshots use ordinary template text and escaped backticks.
# An unescaped interpolation, an unknown escape or a missing closing delimiter
# makes the selected entry ineligible.
STRING_LITERAL = re.compile(r' = `\n"((?:\\`|[^\\`$]|\$(?!\{))+)"\n`;\n')


def qwen_base_prompt_scenarios(read_blob: Callable[[str], bytes | None]) -> list[dict]:
    """Return reviewed base-prompt fixtures from one commit's normal file blobs."""
    try:
        snapshot, tests, builder, client = [
            (read_blob(path) or b'').decode('utf-8') for path in (SNAPSHOT, TEST, BUILDER, CLIENT)
        ]
    except UnicodeDecodeError:
        return []
    if (
        not snapshot.startswith('// Vitest Snapshot v1, ')
        or 'export function getCoreSystemPrompt(' not in builder
        or "interactionMode: SystemPromptInteractionMode = 'interactive'" not in builder
        or 'autoMemory: this.config.getAutoMemoryPrompt()' not in client
    ):
        return []

    scenarios = []
    for slug, model, suite, name in CASES:
        test_start = f"  it('{name}', () => {{\n"
        suite_start = f"describe('{suite}', () => {{\n"
        if tests.count(test_start) != 1 or tests.count(suite_start) != 1:
            continue
        _, _, test_in_suite = tests.partition(suite_start)
        setup, _, body = test_in_suite.partition(test_start)
        body, close, _ = body.partition('\n  });')
        if not close or "\n});\n" in setup:
            continue
        if model is None:
            verified = (
                "vi.stubEnv('SANDBOX', undefined);" in setup
                and 'expect(prompt).toMatchSnapshot();' in setup
                and "expectBasePrompt(unsandboxed()," in body
                and "beforeEach(() => resetPromptEnv());" in setup
            )
        else:
            verified = (
                "vi.stubEnv('SANDBOX', undefined);" in setup
                and 'vi.mocked(isGitRepository).mockReturnValue(false);' in setup
                and 'return getCoreSystemPrompt(memory, model);' in setup
                and f"const prompt = modelPrompt('{model}');" in body
                and 'expect(prompt).toMatchSnapshot();' in body
            )
        if not verified:
            continue

        key = f'{suite} > {name} 1'
        assignment = f'\nexports[`{key}`]'
        if snapshot.count(assignment) != 1:
            continue
        _, _, remainder = snapshot.partition(assignment)
        entry = STRING_LITERAL.match(remainder)
        if not entry:
            continue

        conditions = ['getCoreSystemPrompt unit call', 'interactive defaults',
                      'SANDBOX unset by the test', 'no supplied user memory']
        if model is not None:
            conditions.append('Git repository detection mocked false')
        else:
            conditions.extend(['no supplied model', 'custom system prompt overrides unset'])
        scenarios.append({
            'id': f'qwen-core-base-{slug}',
            'scenario': 'getCoreSystemPrompt',
            'model': model,
            'classification': 'upstream-base-prompt-test-fixture',
            'description': (
                'Complete base prompt asserted by the upstream unit test. '
                'The main session builds its outgoing system message from this base and runtime layers.'
            ),
            'scope': 'core-base-prompt-only',
            'conditions': conditions,
            'source_path': SNAPSHOT,
            'source_selector': key,
            'evidence_paths': [TEST, BUILDER, CLIENT],
            'content': entry[1].replace(r'\`', '`').encode('utf-8'),
        })
    return scenarios
