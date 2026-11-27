"""Markdown-only extraction for Codex, ZCode, Gemini CLI and Kimi Code."""

from __future__ import annotations

from collections.abc import Callable
from hashlib import sha256
import json
from pathlib import PurePosixPath
import re

from .scenarios_a import codex_base_instruction_scenarios
from .scenarios_gemini import gemini_system_instruction_scenarios


Reader = Callable[[str], bytes | None]
ZCODE = 'apps/zcode-cli/packages/core/src/'
KIMI = 'packages/agent-core-v2/src/'
RUST_TOOLS = 'codex-rs/core/src/tools/handlers/'
GEMINI_TOOL_SNAPSHOTS = 'packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap'

TS_LITERAL = r'''(?:"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'|`(?:[^`\\]|\\.)*`)'''
RUST_NORMAL = r'"(?:[^"\\]|\\.)*"'
RUST_DESCRIPTION = re.compile(
    r'^\s*name:\s*(?P<name>"[a-z0-9_]+"|[A-Z0-9_]+)\.to_string\(\),\s*'
    r'description:\s*(?:r(?P<hashes>#+)"(?P<raw>.*?)"(?P=hashes)|(?P<normal>'
    + RUST_NORMAL + r'))\s*\.(?:to_string|into)\(\),',
    re.MULTILINE | re.DOTALL,
)


def entry(category, name, text, path, description, model=None):
    result = {
        'category': category,
        'name': re.sub(r'[^A-Za-z0-9._-]+', '-', name).strip('.-').lower(),
        'text': text,
        'source_path': path,
        'description': description,
    }
    if model is not None:
        result['model'] = model
    return result


def blob_text(read_blob: Reader, path: str) -> str:
    raw = read_blob(path)
    return raw.decode('utf-8') if raw else ''


def scenarios_as_markdown(scenarios):
    return [
        entry(
            'system-prompts', item['id'], item['content'].decode('utf-8'),
            item['source_path'], ' '.join([
                f"{item['role']} 角色。", *item['assumptions'], *item['limitations'],
                '依据文件 ' + '、'.join(item['evidence_paths']) + '。',
            ]), item['model'],
        )
        for item in scenarios
    ]


def direct_markdown(source_id, read_blob, paths):
    results = []
    for path in paths:
        file = PurePosixPath(path)
        if file.suffix not in ('.md', '.txt', '.hbs'):
            continue

        skill_root = None
        category = None
        if source_id == 'codex':
            if path.startswith('codex-rs/skills/src/assets/samples/') and file.suffix == '.md':
                skill_root = 5
            elif (
                path in (
                    'codex-rs/models-manager/prompt.md',
                    'codex-rs/protocol/src/prompts/base_instructions/default.md',
                    'codex-rs/core/templates/collab/experimental_prompt.md',
                )
                or re.fullmatch(r'codex-rs/core/[^/]+_prompt\.md', path)
                or re.fullmatch(
                    r'codex-rs/prompts/templates/(?:compact|realtime|review|permissions/.+)/[^/]+\.md',
                    path,
                )
            ):
                category = 'system-prompts'
        elif source_id == 'zcode':
            if re.fullmatch(
                r'apps/zcode-cli/packages/[^/]+/skills/[^/]+/(?:[^/]+/)?[^/]+\.md', path
            ) and '/examples/CLAUDE_MD_TESTING.md' not in path:
                skill_root = 4
        elif source_id == 'gemini-cli':
            if path.startswith('packages/core/src/skills/builtin/') and file.suffix == '.md':
                skill_root = 5
        elif source_id == 'kimi-code':
            if path.startswith('skills/use-kimi-code/'):
                skill_root = 1
            elif path.startswith(KIMI + 'features/skill/catalog/builtin/'):
                skill_root = 7
            elif (
                path.startswith(KIMI + 'app/agentProfileCatalog/')
                or path.endswith(('/profile/init.md', '/profile/explore-overlay.md'))
            ):
                category = 'system-prompts'
            elif path.startswith(KIMI) and '/tools/' in path and file.suffix == '.md':
                category = 'tools'

        if skill_root is not None:
            name = '-'.join((*file.parts[skill_root:-1], file.stem))
            category = 'skills'
            description = '上游技能正文或配套说明。技能注册、可用范围及加载条件由运行时决定。'
        elif category == 'tools':
            name = '-'.join((*file.parts[4:-1], file.stem))
            description = '上游工具描述或条件补充文本。模板变量和分支保留原样。'
        elif category == 'system-prompts':
            name = '-'.join((file.parent.name, file.stem))
            description = '上游提示词模板或条件片段。适用范围取决于模型、角色和配置，模板变量保留原样。'
        else:
            continue

        text = blob_text(read_blob, path)
        if text.strip():
            results.append(entry(category, name, text, path, description))
    return results


def codex_tools(read_blob, paths):
    output = []
    protocol_models = blob_text(read_blob, 'codex-rs/protocol/src/models.rs')
    for path in paths:
        if not path.startswith(RUST_TOOLS) or not path.endswith('_spec.rs') or path.endswith('/test_sync_spec.rs'):
            continue
        source = blob_text(read_blob, path)
        for match in RUST_DESCRIPTION.finditer(source):
            name = match['name']
            if name.startswith('"'):
                name = json.loads(name)
            else:
                declaration = rf'\bconst {name}:\s*&str\s*=\s*"([a-z0-9_]+)"'
                constant = re.search(declaration, source)
                if constant is None and name == 'VIEW_IMAGE_TOOL_NAME':
                    constant = re.search(declaration, protocol_models)
                if constant is None:
                    continue
                name = constant[1]
            try:
                text = match['raw'] if match['raw'] is not None else json.loads(match['normal'])
            except ValueError:
                continue
            if text.strip():
                output.append(entry(
                    'tools', name, text, path,
                    'Rust 工具规格中的字面量 description。实际可用模型和权限由运行时决定。',
                ))
    return output


def ts_decode(literal):
    body = literal[1:-1]
    if '${' in body:
        raise ValueError('Interpolated string')
    escapes = {
        'n': '\n', 'r': '\r', 't': '\t', '"': '"', "'": "'", '`': '`', '\\': '\\',
    }

    def unescape(match):
        escaped = match[1]
        if escaped.startswith('u') and len(escaped) == 5:
            return chr(int(escaped[1:], 16))
        if escaped not in escapes:
            raise ValueError('Unsupported TypeScript escape')
        return escapes[escaped]

    return re.sub(r'\\(u[0-9a-fA-F]{4}|[\s\S])', unescape, body)


def ts_literal_expression(source, token):
    expression = (
        rf'(?P<literal>{TS_LITERAL})|\[\s*(?P<array>(?:{TS_LITERAL}\s*,\s*)+)'
        r'\]\.join\("\\n"\)(?P<trailing_line>\s*\+\s*"\\n")?'
    )
    match = re.search(rf'(?m)^\s*{token}\s*(?:{expression})\s*[;,]', source)
    if not match:
        return None
    try:
        if match['literal'] is not None:
            return ts_decode(match['literal'])
        text = '\n'.join(ts_decode(value[0]) for value in re.finditer(TS_LITERAL, match['array']))
        return text + ('\n' if match['trailing_line'] else '')
    except ValueError:
        return None


def zcode_literals(read_blob):
    system_sections = {
        'context/sections/cli-prefix.ts': ('CLI_PREFIX_PROMPT',),
        'context/sections/identity.ts': (
            'DEFAULT_AGENT_IDENTITY', 'OUTPUT_STYLE_AGENT_IDENTITY', 'SECURITY_NOTICE',
        ),
        'context/dynamic-sections.ts': (
            'COMMUNICATION_PROMPT', 'PRONOUNS_PROMPT', 'ACTION_CAUTION_PROMPT',
            'CONTEXT_MANAGEMENT_PROMPT', 'ACT_DONT_REDERIVE_PROMPT', 'FINISHING_WORK_PROMPT',
            'MEMORY_NOTES_PROMPT',
        ),
    }
    tool_sections = {
        'tool/handlers/ask-user-question.ts': 'ASK_USER_QUESTION_DESCRIPTION',
        'tool/handlers/edit.ts': 'EDIT_PROVIDER_DESCRIPTION',
        'tool/handlers/glob.ts': 'GLOB_TOOL_DESCRIPTION',
        'tool/handlers/grep.ts': 'GREP_TOOL_DESCRIPTION',
        'tool/handlers/plan-mode-prompts.ts': 'ENTER_PLAN_MODE_PROVIDER_DESCRIPTION',
        'tool/handlers/read.ts': 'READ_PROVIDER_DESCRIPTION',
        'tool/handlers/skill.ts': None,
        'tool/handlers/todo.ts': None,
        'tool/handlers/write.ts': 'WRITE_PROVIDER_DESCRIPTION',
        'tool/search/description.ts': 'NATIVE_TOOL_SEARCH_DESCRIPTION',
    }
    output = []
    for relative, names in system_sections.items():
        path = ZCODE + relative
        source = blob_text(read_blob, path)
        for name in names:
            text = ts_literal_expression(source, rf'(?:export )?const {name}\s*=')
            if text:
                output.append(entry(
                    'system-prompts', name.replace('_', '-'), text, path,
                    '直接解码 ZCode 模型可见提示词段落。是否发送及段落顺序由会话配置决定。',
                ))
    for relative, name in tool_sections.items():
        path = ZCODE + relative
        source = blob_text(read_blob, path)
        description = '直接解码工具的模型可见 description。按适用的工具注册分支使用。'
        if name == 'READ_PROVIDER_DESCRIPTION':
            constants_path = 'apps/zcode-cli/packages/contracts/src/tools/read.ts'
            lines = re.search(
                r'^export const READ_DEFAULT_MAX_LINES = ([0-9_]+);$',
                blob_text(read_blob, constants_path), re.MULTILINE,
            )
            if lines is None:
                continue
            source = source.replace('${READ_DEFAULT_MAX_LINES}', str(int(lines[1].replace('_', ''))))
            description += f' 默认行数来自 {constants_path}，运行时可以继续调整描述。'
        if relative.endswith('/todo.ts'):
            token = r'description:(?=\s*`Create and update a task list)'
        else:
            token = rf'(?:export )?const {name}\s*=' if name else 'description:'
        text = ts_literal_expression(source, token)
        if text:
            output.append(entry(
                'tools', PurePosixPath(path).stem, text, path,
                description,
            ))
    return output


def gemini_tools(read_blob):
    source = blob_text(read_blob, GEMINI_TOOL_SNAPSHOTS)
    pattern = (
        r'^exports\[`coreTools snapshots for specific models > Model: ([a-z0-9.-]+) '
        r'> snapshot for tool: ([a-z0-9_]+) 1`\] = `\n\{\n'
        r'  "description": "((?:[^`\\]|\\.)*?)",\n(?=  "[^"\n]+":)'
    )
    output = []
    for match in re.finditer(pattern, source, re.MULTILINE):
        model, name, description = match.groups()
        try:
            text = ts_decode('`' + description + '`')
        except ValueError:
            continue
        output.append(entry(
            'tools', f'{model}-{name}', text, GEMINI_TOOL_SNAPSHOTS,
            '官方工具模型变体测试快照中的 description。工具可用性及动态参数取决于实际配置。',
            model,
        ))
    return output


def extract(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Return Markdown artifacts from one supported source tree."""
    output = direct_markdown(source_id, read_blob, paths)
    if source_id == 'codex':
        output.extend(scenarios_as_markdown(codex_base_instruction_scenarios(read_blob)))
        output.extend(codex_tools(read_blob, paths))
    elif source_id == 'zcode':
        output.extend(zcode_literals(read_blob))
    elif source_id == 'gemini-cli':
        output.extend(scenarios_as_markdown(gemini_system_instruction_scenarios(read_blob)))
        output.extend(gemini_tools(read_blob))

    seen = set()
    for item in output:
        key = item['category'], item['name']
        if key in seen:
            digest = sha256((item['source_path'] + '\n' + item['text']).encode()).hexdigest()[:10]
            item['name'] += '-' + digest
            key = item['category'], item['name']
        if key in seen:
            raise ValueError(f'Duplicate Markdown artifact: {source_id}/{key[0]}/{key[1]}')
        seen.add(key)
    return output
