"""Recover complete model-specific Gemini CLI test system instructions.

The Vitest fixture stores the full string returned by getCoreSystemPrompt.
Only its reviewed string syntax is decoded, without loading JavaScript.
"""

from __future__ import annotations

from collections.abc import Callable
from hashlib import sha256
import re

from .scenarios_a import BaseInstructionScenario


SNAPSHOT_PATH = 'packages/core/src/core/__snapshots__/prompts.test.ts.snap'
TEST_EVIDENCE = {
    'packages/core/src/core/prompts.test.ts':
        'c3afa22682f350d648231b1ac6511aebb11683f2ac580def80469dd4f336b5fb',
    'packages/core/src/config/models.ts':
        '75d0f4c088606e211639ef70296558c428feb42d2dd3f7453b0325376fde67a0',
}
SNAPSHOT_GROUP = 'Core System Prompt (prompts.ts) > '
SCENARIO_NAMES = {
    'gemini-3-pro-preview': 'should use chatty system prompt for preview model',
    'gemini-3-flash-preview': 'should use chatty system prompt for preview flash model',
    'gemini-2.5-pro': 'should use legacy system prompt for non-preview model',
}
STRING_BLOCK = re.compile(r'\n"((?:[^\\`]|\\`)+)"\n`;(?:\n|\Z)')


def gemini_system_instruction_scenarios(
    read_blob: Callable[[str], bytes | None],
) -> list[BaseInstructionScenario]:
    """Return complete system strings for three explicitly mocked model cases."""
    for path, expected in TEST_EVIDENCE.items():
        raw = read_blob(path)
        if raw is None or sha256(raw).hexdigest() != expected:
            raise ValueError(f'Gemini CLI snapshot test evidence needs review: {path}')

    snapshot = read_blob(SNAPSHOT_PATH)
    if snapshot is None:
        raise ValueError(f'Gemini CLI prompt snapshot is missing: {SNAPSHOT_PATH}')
    source = snapshot.decode('utf-8')
    if not source.startswith('// Vitest Snapshot v1, '):
        raise ValueError('Gemini CLI prompt snapshot format needs review')

    scenarios: list[BaseInstructionScenario] = []
    for model, test_name in SCENARIO_NAMES.items():
        label = f'{SNAPSHOT_GROUP}{test_name} 1'
        separator = f'\nexports[`{label}`] = `'
        parts = source.split(separator)
        if len(parts) != 2:
            raise ValueError(f'Expected one Gemini CLI snapshot for {model}')
        block = STRING_BLOCK.match(parts[1])
        if block is None or '${' in block[1]:
            raise ValueError(f'Unreviewed Gemini CLI snapshot string syntax for {model}')
        content = block[1].replace(r'\`', '`').encode('utf-8')

        scenarios.append({
            'id': f'fixture-{model}-system-instructions',
            'model': model,
            'role': 'system',
            'scope': 'complete-fixture-system-instruction',
            'source_path': SNAPSHOT_PATH,
            'evidence_paths': list(TEST_EVIDENCE),
            'assumptions': [
                f'上游测试项 {test_name} 将活动模型设为 {model}。',
                '使用固定的 Linux 交互测试环境和默认审批模式。测试关闭自定义覆盖，使用模拟的工具、项目及主目录配置。',
            ],
            'limitations': [
                '内容是此合成测试条件下 getCoreSystemPrompt 的完整返回值。',
                '生产会话的工具、技能、扩展、记忆和模型设置可能改变实际提示词。API 工具声明及其他会话消息独立于此字符串。',
            ],
            'content': content,
        })
    return scenarios
