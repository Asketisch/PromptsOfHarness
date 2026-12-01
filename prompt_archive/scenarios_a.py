"""Lossless Codex base-instruction scenarios from the bundled model catalog.

Pass a reader pinned to one Git tree to codex_base_instruction_scenarios.
The adapter verifies the reviewed renderer and message projection before
decoding the catalog. It does not execute upstream code or emit a full request.
"""

from __future__ import annotations

from collections.abc import Callable
from hashlib import sha256
import json
import re
from typing import TypedDict


CATALOG_PATH = 'codex-rs/models-manager/models.json'
RENDERER_EVIDENCE = {
    'codex-rs/prompts/src/model_instructions.rs':
        'e53d3d2b7196b5520ebfa0d9a010b07c6e5925c1d0ef2619d4b1ad5498e2b78f',
    'codex-rs/prompts/src/model_messages.rs':
        'ed80b0da01a8a6591407d16597a87860bde602974abe086f4f53043e4d589b9e',
    'codex-rs/core/src/context/base_instructions.rs':
        '62a326271c0dc7f413c2ffc8e0d684b08fac6c3d4c6348f968344fcdc72bbf6c',
}
CONTEXT_EVIDENCE = (
    'codex-rs/models-manager/src/lib.rs',
    'codex-rs/models-manager/src/model_info.rs',
    'codex-rs/core/src/config/mod.rs',
    'codex-rs/core/src/session/mod.rs',
    'codex-rs/core/src/session/world_state.rs',
    'codex-rs/core/src/client.rs',
)
LITERAL_EXAMPLES = ('plugin://{{plugin_id}}', 'app://{{connector_id}}')


class BaseInstructionScenario(TypedDict):
    id: str
    model: str
    role: str
    scope: str
    source_path: str
    evidence_paths: list[str]
    assumptions: list[str]
    limitations: list[str]
    content: bytes


def codex_base_instruction_scenarios(
    read_blob: Callable[[str], bytes | None],
) -> list[BaseInstructionScenario]:
    """Return exact UTF-8 developer base-message text for supported catalog models.

    Raises ValueError when the renderer evidence changes or when the catalog
    contains an unreviewed representation. The caller should surface the
    error and avoid reusing any previously generated scenarios.
    """
    for path, expected in RENDERER_EVIDENCE.items():
        data = read_blob(path)
        if data is None or sha256(data).hexdigest() != expected:
            raise ValueError(f'Codex scenario renderer evidence needs review: {path}')

    raw_catalog = read_blob(CATALOG_PATH)
    if raw_catalog is None:
        raise ValueError(f'Codex bundled model catalog is missing: {CATALOG_PATH}')
    catalog = json.loads(raw_catalog)
    models = catalog.get('models') if isinstance(catalog, dict) else None
    if not isinstance(models, list) or not models:
        raise ValueError('Codex bundled model catalog has no model entries')

    scenarios: list[BaseInstructionScenario] = []
    seen: set[str] = set()
    for model in models:
        slug = model.get('slug') if isinstance(model, dict) else None
        if not isinstance(slug, str) or not re.fullmatch(r'[a-z0-9][a-z0-9._-]*', slug):
            raise ValueError(f'Invalid Codex catalog model slug: {slug!r}')
        if slug in seen:
            raise ValueError(f'Duplicate Codex catalog model slug: {slug}')
        seen.add(slug)

        messages = model.get('model_messages')
        if not isinstance(messages, dict) or messages.get('instructions_variables') is not None:
            raise ValueError(f'Unreviewed Codex base-instruction representation for {slug}')
        instructions = messages.get('instructions_template')
        if not isinstance(instructions, str) or not instructions:
            raise ValueError(f'Codex catalog entry lacks nonempty literal base instructions for {slug}')

        # These forms are usage examples. Verify all other possible template
        # delimiters are absent, and retain the original examples in the output.
        inspected = instructions
        for literal in LITERAL_EXAMPLES:
            inspected = inspected.replace(literal, '')
        if any(delimiter in inspected for delimiter in ('{{', '{%', '${')):
            raise ValueError(f'Unreviewed Codex instruction placeholder for {slug}')

        scenarios.append({
            'id': f'bundled-{slug}-base-instructions',
            'model': slug,
            'role': 'developer',
            'scope': 'complete-model-base-message',
            'source_path': CATALOG_PATH,
            'evidence_paths': [*RENDERER_EVIDENCE, *CONTEXT_EVIDENCE],
            'assumptions': [
                '使用本提交内嵌的模型目录及一个新会话，未继承历史基础指令。',
                '未覆写指令或模型目录，未禁用 personality，并显式启用 tools.update_plan，保留目录提供的基础指令原文。',
            ],
            'limitations': [
                '保存完整模型基础指令消息的文本。工具声明、协作模式、审批、权限、环境、技能、插件、持久模式与用户消息由运行时独立组装。',
                '模型目录可由服务端刷新。私有部署、远端模型状态和宿主应用注入内容无法由内嵌目录验证。',
                '目录中 plugin:// 与 app:// 的双花括号是上游字面用法示例，保留原样。',
            ],
            'content': instructions.encode('utf-8'),
        })
    return scenarios
