"""Markdown-only extraction for Mistral Vibe.

Vibe ships two prompt stacks: the Python product layer under `vibe/` and the
Rust Unified Harness core under `harness/core/`. Both are read statically;
no upstream code is imported or executed.
"""

from __future__ import annotations

from collections.abc import Callable
import json
import re

from . import pystatic


Reader = Callable[[str], bytes | None]

PROMPTS_DIR = 'vibe/core/prompts/'
RUST_PROMPT_DIR = 'harness/core/src/core/prompt/'
DEFAULT_PROMPTS = RUST_PROMPT_DIR + 'default_prompts.json'
GUIDANCE_RS = RUST_PROMPT_DIR + 'guidance.rs'
SKILLS_PROMPT_RS = 'harness/core/src/core/features/skills/prompt.rs'
SUBAGENTS_PROMPT_RS = 'harness/core/src/core/features/subagents/prompts.rs'
SURFACE_INSTRUCTIONS = 'vibe/app_server/_surface_instructions.py'

# Product prompt variants. A session enables exactly one of them, chosen by
# `system_prompt_id`, so they are archived side by side and never merged.
PROMPT_VARIANTS: dict[str, str] = {
    'cli.md': 'cli',
    'cli_2026-07_v2.md': 'cli-2026-07-v2',
    'cli_2026-08_v3.md': 'cli-2026-08-v3',
    'cli_ml4_2026-10_v2.md': 'cli-ml4-2026-10-v2',
    'explore.md': 'explore',
    'minimal.md': 'minimal',
    'tests.md': 'tests',
}

# Utility prompts appended on demand, one at a time, by the session runtime.
PROMPT_LAYERS: dict[str, str] = {
    'agents_doc.md': 'agents-doc',
    'project_context.md': 'project-context',
    'dangerous_directory.md': 'dangerous-directory',
    'session_title.md': 'session-title',
    'turn_summary.md': 'turn-summary',
    'vision_describe.md': 'vision-describe',
    'worktree_name.md': 'worktree-name',
}

# `default_prompts.json` groups. Each group is one coherent block of model
# visible text, archived as its own layer.
RUST_PROMPT_GROUPS: dict[str, str] = {
    'agent_messages': 'agent-messages',
    'agent_tools': 'agent-tools',
    'programs': 'programs',
    'compaction': 'compaction',
    'instructions': 'instructions',
}

# Top-level string constants of `default_prompts.json`.
RUST_PROMPT_SCALARS: dict[str, str] = {
    'wait_description': 'wait-description',
    'discovery_description': 'discovery-description',
    'rejected_input_note': 'rejected-input-note',
}

# Stock guidance text of the Rust core prompt module.
RUST_GUIDANCE_CONSTANTS: dict[str, str] = {
    'STOCK_INTRO': 'stock-intro',
    'STOCK_AUTHORIZATION': 'stock-authorization',
    'SKILLS_POINTER': 'skills-pointer',
    'PROGRAMMATIC_POINTER': 'programmatic-pointer',
}

# Client-facing blocks appended after the product prompt.
SURFACE_BLOCKS: dict[str, str] = {
    '_DISPLAY': 'surface-display',
    '_RESPONSE_FORMATS': 'surface-response-formats',
    '_RESPONSE_FORMAT_OPENING': 'surface-response-format-opening',
    '_DESKTOP_IDENTITY': 'surface-desktop-identity',
    '_DESKTOP_RENDERING': 'surface-desktop-rendering',
    '_FINAL_MESSAGE': 'surface-final-message',
}

RUST_STRING = re.compile(r'"(?:\\.|[^"\\])*"', re.S)
RUST_CONST = re.compile(
    r'\bconst\s+(?P<name>[A-Z0-9_]+)\s*:\s*&str\s*=\s*(?P<literal>"(?:\\.|[^"\\])*")\s*;',
    re.S,
)
RUST_RAW_STRING = re.compile(r'r(?P<hashes>#+)"(?P<body>.*?)"(?P=hashes)', re.S)


def entry(category: str, name: str, text: str, path: str, description: str, rel_path: str) -> dict:
    return {
        'category': category,
        'name': name,
        'rel_path': rel_path,
        'text': text,
        'source_path': path,
        'description': description,
    }


def blob_text(read_blob: Reader, path: str) -> str:
    raw = read_blob(path)
    return raw.decode('utf-8') if raw else ''


def decode_rust_string(literal: str) -> str:
    """Decode the escape sequences of a reviewed Rust string literal."""
    body = literal[1:-1]
    escapes = {
        'n': '\n', 'r': '\r', 't': '\t', '0': '\0', '\\': '\\',
        '"': '"', "'": "'", 'b': '\b', 'f': '\f', 'v': '\v',
    }
    return re.sub(
        r'\\u\{([0-9a-fA-F]+)\}|\\x([0-9a-fA-F]{2})|\\(u[0-9a-fA-F]{4})|\\(\r?\n)|\\([\s\S])',
        lambda m: (
            chr(int(m[1], 16)) if m[1]
            else chr(int(m[2], 16)) if m[2]
            else chr(int(m[3][1:], 16)) if m[3]
            else '' if m[4]
            else escapes.get(m[5], m[5])
        ),
        body,
    )


def prompt_variants(read_blob: Reader) -> list[dict]:
    """Extract the mutually exclusive product system-prompt variants."""
    output: list[dict] = []
    for filename, slug in PROMPT_VARIANTS.items():
        path = PROMPTS_DIR + filename
        text = blob_text(read_blob, path)
        if not text.strip():
            continue
        output.append(entry(
            'system-prompts', slug, text, path,
            '产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。',
            f'{slug}.md',
        ))
    return output


def prompt_layers(read_blob: Reader) -> list[dict]:
    """Extract the utility prompt layers appended on demand."""
    output: list[dict] = []
    for filename, slug in PROMPT_LAYERS.items():
        path = PROMPTS_DIR + filename
        text = blob_text(read_blob, path)
        if not text.strip():
            continue
        output.append(entry(
            'system-prompts', slug, text, path,
            '按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。',
            f'layers/{slug}.md',
        ))
    return output


def rust_default_prompts(read_blob: Reader) -> list[dict]:
    """Extract the Rust core's default prompt text groups."""
    raw = blob_text(read_blob, DEFAULT_PROMPTS)
    if not raw.strip():
        return []
    data = json.loads(raw)
    if not isinstance(data, dict):
        return []

    output: list[dict] = []
    for group, slug in RUST_PROMPT_GROUPS.items():
        values = data.get(group)
        if not isinstance(values, dict):
            continue
        body = '\n\n'.join(
            f'## {key}\n\n{text}' for key, text in values.items() if isinstance(text, str) and text
        )
        if not body.strip():
            continue
        output.append(entry(
            'system-prompts', slug, body, DEFAULT_PROMPTS,
            'Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。',
            f'layers/{slug}.md',
        ))

    for key, slug in RUST_PROMPT_SCALARS.items():
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            continue
        output.append(entry(
            'system-prompts', slug, value, DEFAULT_PROMPTS,
            'Rust 统一 Harness 内核的默认提示词常量。',
            f'layers/{slug}.md',
        ))
    return output


def rust_guidance(read_blob: Reader) -> list[dict]:
    """Extract the Rust core's stock guidance text."""
    source = blob_text(read_blob, GUIDANCE_RS)
    if not source.strip():
        return []
    constants = {
        match['name']: decode_rust_string(match['literal'])
        for match in RUST_CONST.finditer(source)
    }
    output: list[dict] = []
    for const_name, slug in RUST_GUIDANCE_CONSTANTS.items():
        text = constants.get(const_name)
        if not text or not text.strip():
            continue
        output.append(entry(
            'system-prompts', slug, text, GUIDANCE_RS,
            'Rust 统一 Harness 内核的系统提示词通用引导句。是否注入取决于 `settings.prompts.guidance`。',
            f'layers/{slug}.md',
        ))
    return output


def rust_catalog_prompts(read_blob: Reader) -> list[dict]:
    """Extract the model-visible skill and agent catalog templates of the Rust core."""
    output: list[dict] = []

    skills_source = blob_text(read_blob, SKILLS_PROMPT_RS)
    if skills_source.strip():
        rules = [match.group('body').strip() for match in RUST_RAW_STRING.finditer(skills_source)]
        body = '\n\n'.join(text for text in rules if text)
        if body:
            body += '\n\n## Skill catalog\n\n- <name>: <description>'
        if body:
            output.append(entry(
                'system-prompts', 'skills-catalog', body, SKILLS_PROMPT_RS,
                'Rust 内核在系统提示词中渲染的技能规则段与技能目录格式。目录条目由 `catalog_prompt_section()` 在运行时按可加载技能生成。',
                'layers/skills-catalog.md',
            ))

    subagents_source = blob_text(read_blob, SUBAGENTS_PROMPT_RS)
    if subagents_source.strip() and '"- {}: {}"' in subagents_source:
        limit = re.search(r'MAX_LISTED_AGENT_TYPES: usize = (\d+)', subagents_source)
        max_types = limit.group(1) if limit else '30'
        output.append(entry(
            'system-prompts', 'agent-catalog',
            '子代理目录行的格式为 `- <name>: <description>`。\n\n'
            f'目录由 `catalog_prompt_section()` 渲染：最多列出 {max_types} 个代理类型，'
            '每个名称按原样列出，描述压缩为单行并在词边界截断；被省略时追加 `config_catalog_more` 提示行。',
            SUBAGENTS_PROMPT_RS,
            'Rust 内核在系统提示词中渲染的子代理目录格式与截断规则。目录条目的正文由 `default_prompts.json` 的 `agent_tools` 分组提供。',
            'layers/agent-catalog.md',
        ))
    return output


def surface_instructions(read_blob: Reader) -> list[dict]:
    source = blob_text(read_blob, SURFACE_INSTRUCTIONS)
    if not source.strip():
        return []
    constants = pystatic.module_string_constants(source)
    dicts = pystatic.module_string_dicts(source)

    def resolve(text: str) -> str:
        """Substitute the module's own `{_CONSTANT}` references.

        The constants are plain text, so the braces that surround the
        reference belong to the reference, not to the value.
        """
        for _ in range(3):
            replaced = re.sub(
                r'\{(_[A-Z0-9_]+)\}',
                lambda match: constants.get(match[1], match[0]),
                text,
            )
            if replaced == text:
                break
            text = replaced
        return text

    output: list[dict] = []
    for const_name, slug in SURFACE_BLOCKS.items():
        if const_name in dicts:
            body = '\n\n'.join(
                f'## {key}\n\n{resolve(text)}' for key, text in dicts[const_name].items()
            )
        else:
            body = resolve(constants.get(const_name, ''))
        if not body.strip():
            continue
        output.append(entry(
            'system-prompts', slug, body, SURFACE_INSTRUCTIONS,
            '客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。',
            f'layers/{slug}.md',
        ))
    return output


def extract(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Return Markdown artifacts from the Mistral Vibe source tree."""
    if source_id != 'mistral-vibe':
        return []

    output: list[dict] = []
    output.extend(prompt_variants(read_blob))
    output.extend(prompt_layers(read_blob))
    output.extend(rust_default_prompts(read_blob))
    output.extend(rust_guidance(read_blob))
    output.extend(rust_catalog_prompts(read_blob))
    output.extend(surface_instructions(read_blob))

    seen = set()
    for item in output:
        key = item['category'], item['name']
        if key in seen:
            raise ValueError(f'Duplicate Markdown artifact: {source_id}/{key[0]}/{key[1]}')
        seen.add(key)
    return output
