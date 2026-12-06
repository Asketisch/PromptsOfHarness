"""Integrate model-visible system instructions where upstream ordering is verified."""

from __future__ import annotations

from hashlib import sha256
import re

from .markdown_a import KIMI, ZCODE, Reader, TS_LITERAL, ts_decode, ts_literal_expression, zcode_literals
from .markdown_c import JS_EXPRESSION, _decode_js


ZCODE_CONTEXT = ZCODE + 'context/'
KIMI_PROFILE = KIMI + 'app/agentProfileCatalog/'
ZCODE_EVIDENCE = {
    ZCODE_CONTEXT + 'builder.ts':
        'f4db01ea39aa8b284dce015afc8d75082941a346b2226b29209d3216fa1cda8f',
    ZCODE_CONTEXT + 'dynamic-sections.ts':
        '1990c60ae1c75cdd136375d9dbd4d414532f364dafb09b1c39dc529f23ae70dc',
    ZCODE_CONTEXT + 'sections/env-info.ts':
        '499dd3d89021ee7991b0e6f2f26ecaf9dc3a80f3453f04bf0a793a0937af44b7',
    ZCODE_CONTEXT + 'sections/identity.ts':
        'c313c23c92c32651370dce27cd63e3e59afe357bf9200e9ff05811792fe80a25',
    ZCODE_CONTEXT + 'sections/memory.ts':
        '61634d05f5108f424d17a8c6c89899ca730bb53594521fbeb95150d96721d9e8',
    ZCODE + 'memory/project-memory-retrieval-branch.ts':
        'daabcbaed6d283021ace2d6241504cbc76209e33e8b489c96ad0e5f3f0131d32',
    ZCODE_CONTEXT + 'total-tokens.ts':
        '3e7a635f1e47f9e1f20f6634cb195d61a9ba7e3e1927edc84531a395b65c826e',
}
KIMI_EVIDENCE = {
    KIMI + '_base/utils/render-prompt.ts':
        'faacfccd4024d0f78963f866dcf5c5296570689e3e7c4d7579d0b966c5f4347a',
    KIMI_PROFILE + 'profile-shared.ts':
        '5fe6f5814b82475ebb10fec31c20d14dbac2b8c5001c58157b44c4e5931b1c0b',
    KIMI_PROFILE + 'organizationInstructions.ts':
        'dd645de0a76782732b689fe76ffea8e96bc762b0e890cc85110df79a99388db5',
    KIMI + 'session/agentLifecycle/profile/profiles.ts':
        '7b0df7f11f9606866c3e49edf5b4e11915815b115645fa9e8f33ceb7339967e9',
}


def require_text(read_blob: Reader, path: str) -> str:
    blob = read_blob(path)
    if not blob:
        raise ValueError(f'Missing upstream prompt assembly source: {path}')
    return blob.decode('utf-8')


def verify_evidence(read_blob, evidence):
    for path, expected in evidence.items():
        blob = read_blob(path)
        if blob is None or sha256(blob).hexdigest() != expected:
            raise ValueError(f'Upstream prompt assembly evidence needs review: {path}')


def assembled(name, text, source_path, description, evidence_paths):
    return {
        'category': 'assembled-system-prompts', 'name': name, 'text': text,
        'source_path': source_path, 'description': description,
        'evidence_paths': list(evidence_paths),
    }


def message_document(messages):
    return '\n\n'.join(
        f'## `system[{index}]`\n\n````markdown\n{message}\n````'
        for index, message in enumerate(messages)
    )


def zcode_optional_sections(read_blob):
    """Expand known optional sections at their actual dynamic-message positions."""
    paths = [ZCODE_CONTEXT + 'dynamic-sections.ts', ZCODE_CONTEXT + 'sections/memory.ts',
             ZCODE + 'memory/project-memory-retrieval-branch.ts', ZCODE_CONTEXT + 'total-tokens.ts']
    blobs = [read_blob(path) for path in paths]
    if not any(blobs):
        return '', '', ''  # Minimal synthetic fixture; real evidence is verified above.
    if not all(blobs):
        raise ValueError('Missing ZCode optional prompt assembly evidence')
    dynamic, memory, branch, tokens = (blob.decode('utf-8') for blob in blobs)
    skill = re.search(r'if \(tools\.has\("Skill"\) && hasSkills\) \{\s*lines\.push\(\s*(' + TS_LITERAL + r'),', dynamic)
    memory_body = re.search(r'function buildMemoryContent[\s\S]*?return \[([\s\S]*?)\n  \]\.join\("\\n"\)', memory)
    if not skill or not memory_body or 'PROJECT_MEMORY_SEMANTIC_RECALL_ENABLED = false' not in branch:
        raise ValueError('ZCode optional skill or memory prompt changed')
    literals = re.findall(r'^\s*(' + TS_LITERAL + r'),\s*$', memory_body[1], re.M)
    text = '\n'.join(ts_decode(item.replace('${memoryRoot}', '{{memoryRoot}}')) for item in literals)
    if not text.startswith('# Memory\n') or 'After writing the file' not in text:
        raise ValueError('ZCode memory prompt could not be reconstructed')
    budget = re.search(r'const TOTAL_TOKENS_BUDGET = ([0-9_]+);', tokens)
    if not budget or 'formatTotalTokensReminder(TOTAL_TOKENS_BUDGET)' not in tokens:
        raise ValueError('ZCode token reminder changed')
    guidance = '{{#if skill_tool_and_skills_present}}\n# Session-specific guidance\n' + ts_decode(skill[1]) + '\n{{/if}}'
    optional_memory = '{{#if memoryRoot}}\n' + text + '\n{{/if}}'
    optional_budget = '{{#if totalTokensReminder}}\n<total_tokens>' + budget[1].replace('_', '') + ' tokens left</total_tokens>\n{{/if}}'
    return guidance, optional_memory, optional_budget


def zcode_assembled(read_blob):
    verify_evidence(read_blob, ZCODE_EVIDENCE)
    fragments = {
        item['name']: item['text']
        for item in zcode_literals(read_blob) if item['category'] == 'system-prompts'
    }
    identity_path = ZCODE_CONTEXT + 'sections/identity.ts'
    identity = require_text(read_blob, identity_path)
    function = re.search(
        r'export function buildHarnessBlock[^\n]+\n(?P<content>.*?)\n\}', identity, re.DOTALL,
    )
    if function is None:
        raise ValueError('ZCode harness block was not found')
    content = function['content']
    choices = re.search(r'\?\s*("(?:[^"\\]|\\.)*")\s*:\s*("(?:[^"\\]|\\.)*");', content)
    if choices is None:
        raise ValueError('ZCode harness delivery branches were not found')

    try:
        guidance, memory, budget = zcode_optional_sections(read_blob)
        dynamic = '\n\n' + '\n\n'.join(section for section in (
            fragments['communication-prompt'], fragments['pronouns-prompt'], fragments['action-caution-prompt'],
            guidance, memory, fragments['context-management-prompt'], fragments['act-dont-rederive-prompt'],
            fragments['finishing-work-prompt'], fragments['memory-notes-prompt'], budget,
        ) if section)
        prefix = fragments['cli-prefix-prompt']
        intro = fragments['default-agent-identity']
        security = fragments['security-notice']
    except KeyError as error:
        raise ValueError(f'Missing ZCode prompt fragment: {error.args[0]}') from error

    results = []
    for cue, label in zip(choices.groups(), ('mid-conversation-system', 'user-reminders')):
        delivery = ts_decode(cue).replace('\\', '\\\\').replace('`', '\\`')
        harness = ts_literal_expression(content.replace('${deliveryNotice}', delivery), 'return')
        if harness is None:
            raise ValueError('ZCode harness message could not be decoded')
        stable = f'\n{intro}\n\n{security}\n\n{harness}'
        results.append(assembled(
            f'zcode-main-{label}', message_document((prefix, stable, dynamic)),
            ZCODE_CONTEXT + 'builder.ts',
            '默认主代理的三个 system 消息，按 ContextBuilder 的实际顺序记录。可选技能引导、记忆目录和 token 预算以条件标记保留；未设置自定义提示词、输出样式或额外 system 片段。'
            '代码块的分隔符和标题用于标记消息边界。环境、项目说明和日期通过其他消息发送。',
            [*ZCODE_EVIDENCE, ZCODE_CONTEXT + 'sections/cli-prefix.ts'],
        ))
    return results


def kimi_assembled(read_blob):
    verify_evidence(read_blob, KIMI_EVIDENCE)
    source_path = KIMI_PROFILE + 'system.md'
    base = require_text(read_blob, source_path)
    shared_path = KIMI_PROFILE + 'profile-shared.ts'
    shared = require_text(read_blob, shared_path)
    org_path = KIMI_PROFILE + 'organizationInstructions.ts'
    org = require_text(read_blob, org_path)
    def constant(source, name):
        match = re.search(rf'^(?:export )?const {name}\s*=\s*({JS_EXPRESSION});', source, re.M)
        if match is None:
            raise ValueError(f'Kimi default guidance changed: {name}')
        return _decode_js(match[1])
    def conditional(flag, text):
        return '{{#if ' + flag + '}}' + text + '{{/if}}'
    org_hint = constant(org, 'ORGANIZATION_INSTRUCTIONS_HINT')
    org_tag = constant(org, 'ORGANIZATION_INSTRUCTIONS_TAG')
    skills = ('\n\n# Skills\n\n' +
              conditional('skill_tool_active', constant(shared, 'SKILLS_SECTION_PROSE')) +
              conditional('skill_tool_inactive', constant(shared, 'SKILLS_SECTION_INACTIVE_PROSE')) +
              '\n\n${skills}\n\n')
    slots = {
        'role_additional': '',
        'product_name': constant(shared, 'DEFAULT_PRODUCT_NAME'),
        'reply_style_guide': constant(shared, 'DEFAULT_REPLY_STYLE_GUIDE'),
        'notify_user_guidance': conditional('notify_user_active', ' ' + constant(shared, 'NOTIFY_USER_GUIDANCE')),
        'plan_mode_guidance': conditional('plan_mode_available', constant(shared, 'PLAN_MODE_GUIDANCE') + '\n\n'),
        'todo_list_guidance': conditional('todo_list_active', constant(shared, 'TODO_LIST_GUIDANCE') + '\n\n'),
        'windows_notes': conditional('windows', '\n\n' + constant(shared, 'WINDOWS_NOTES') + '\n\n'),
        'additional_dirs_section': conditional('additional_dirs_present', '\n\n## Additional Directories\n\n' + constant(shared, 'ADDITIONAL_DIRS_SECTION_PROSE') + '\n\n${additional_dirs_info}\n\n'),
        'organization_section': conditional(
            'organization_instructions_present',
            f'# Organization Instructions\n\n{org_hint}\n\n<{org_tag}>\n'
            '${organization_instructions}\n'
            f'</{org_tag}>\n\n',
        ),
        'skills_section': conditional('skills_present', skills),
        'plugin_sections': conditional('plugin_sections_present', '\n\n# Plugin Instructions\n\n' + constant(shared, 'PLUGIN_SECTIONS_PROSE') + '\n\n${plugin_sections}\n\n'),
        'coding_section': require_text(read_blob, KIMI_PROFILE + 'coding.md') + '\n',
        'delivering_work_section': require_text(read_blob, KIMI_PROFILE + 'delivering-work.md') + '\n',
        'agents_section': require_text(read_blob, KIMI_PROFILE + 'project-information.md').replace(
            '${agents_md_update}', ' If you change anything an `AGENTS.md` documents, update that `AGENTS.md` to match.',
        ),
    }
    for key in ('role_additional', 'coding_section', 'delivering_work_section', 'agents_section'):
        if base.count('${' + key + '}') != 1:
            raise ValueError(f'Unexpected Kimi Code template slot: {key}')
    text = re.sub(r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}', lambda match: slots.get(match[1], match[0]), base)
    # Nested guidance slots are introduced by the delivering-work template.
    text = re.sub(r'\$\{(plan_mode_guidance|todo_list_guidance)\}', lambda match: slots[match[1]], text)
    return [assembled(
        'kimi-default-agent-template', text, source_path,
        '默认可写 agent 的 system 模板：按源码顺序嵌入编码、交付、项目说明及各工具条件指导，并使用默认产品名和回复风格。'
        '花括号标注互斥或可选条件，环境、用户配置、项目文件、技能清单、插件内容和组织级指令由运行时提供。',
        [*KIMI_EVIDENCE, *[KIMI_PROFILE + name for name in (
            'coding.md', 'delivering-work.md', 'project-information.md',
        )]],
    )]


def extract(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Return assembled Markdown when its message order or template slots are verified."""
    if source_id == 'zcode':
        return zcode_assembled(read_blob)
    if source_id == 'kimi-code':
        return kimi_assembled(read_blob)
    return []
