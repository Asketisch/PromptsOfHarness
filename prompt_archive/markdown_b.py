"""Extract upstream prompt text and model-facing tool guidance."""

from __future__ import annotations

from collections.abc import Callable
import json
from pathlib import PurePosixPath
import re

from .scenarios_b import deepseek_scenarios
from .scenarios_qwen import qwen_base_prompt_scenarios


JS_STRING = r"""(?:'(?:\\.|[^'\\\r\n])*'|"(?:\\.|[^"\\\r\n])*"|`(?:\\[\s\S]|[^`\\])*`)"""
SLUG = re.compile(r'[^a-z0-9-]+')
SKILL_ROOTS = {
    'qwen-code': re.compile(r'^packages/core/src/skills/bundled/'),
    'deepseek-harness': re.compile(
        r'^packages/(?:preset/agent-preset/skills|connector/[^/]+/skills'
        r'|skill/skill-office/assets/office|sandbox/sandbox-windows-acl/assets/diagnose-windows-sandbox-acl)/'
    ),
    'mimo-code': re.compile(r'^packages/cli/src/skill/builtin/\.bundle/'),
}
SOURCE_TEMPLATES = {
    'mimo-code': re.compile(r'^packages/cli/src/(?:agent|session)/prompt/[^/]+\.txt$'),
    'grok-build': re.compile(
        r'^crates/(?:codegen/xai-grok-agent/templates/[^/]+\.md'
        r'|codegen/xai-grok-shell/src/session/templates/[^/]+\.md'
        r'|common/xai-grok-compaction/src/(?:code_compaction/)?templates/[^/]+\.txt'
        r'|codegen/xai-grok-workspace/templates/auto_mode_classifier_system_prompt\.md)$'
    ),
}


def _string(literal: str) -> str | None:
    """Decode only reviewed JavaScript string escapes, retaining template expressions."""
    text = literal[1:-1]
    escapes = {
        'n': '\n', 'r': '\r', 't': '\t', '\\': '\\',
        "'": "'", '"': '"', '`': '`', '$': '$',
    }
    chunks = []
    offset = 0
    for match in re.finditer(r'\\([\s\S])', text):
        char = match[1]
        if char not in escapes:
            return None
        chunks.extend([text[offset:match.start()], escapes[char]])
        offset = match.end()
    chunks.append(text[offset:])
    return ''.join(chunks)


def extract(
    source_id: str, read_blob: Callable[[str], bytes | None], paths: list[str],
) -> list[dict]:
    """Read normal Git blobs and return Markdown-ready prompt or guidance records."""
    records = []
    names = set()

    def add(category, label, text, source_path, description, *, model=None):
        if not text or not text.strip():
            return
        name = SLUG.sub('-', label.lower()).strip('-')
        unique = name
        suffix = 2
        while (category, unique) in names:
            unique = f'{name}-{suffix}'
            suffix += 1
        names.add((category, unique))
        record = dict(category=category, name=unique, text=text, source_path=source_path,
                      description=description)
        if model is not None:
            record['model'] = model
        records.append(record)

    def read(path):
        blob = read_blob(path)
        if not blob:
            return None
        try:
            return blob.decode('utf-8')
        except UnicodeDecodeError:
            return None

    scenario_adapters = {
        'qwen-code': (qwen_base_prompt_scenarios, 4),
        'deepseek-harness': (deepseek_scenarios, 2),
    }
    if source_id in scenario_adapters:
        load_scenarios, expected_count = scenario_adapters[source_id]
        scenarios = load_scenarios(read_blob)
        if len(scenarios) != expected_count:
            raise ValueError(
                f'{source_id}: expected {expected_count} required prompt scenarios, found {len(scenarios)}. '
                'Review the upstream snapshot evidence before exporting.'
            )
        for scenario in scenarios:
            description = scenario['description']
            if scenario.get('conditions'):
                description += ' Conditions include ' + ', '.join(scenario['conditions']) + '.'
            elif scenario.get('composition'):
                description += f" Headless composition {scenario['composition']}."
            add('system-prompts', scenario['id'], scenario['content'].decode('utf-8'),
                scenario['source_path'], description, model=scenario.get('model'))

    def tool_notes(label, text, path, description):
        add('tools', label, text, path, description)

    for path in sorted(set(paths)):
        p = PurePosixPath(path)
        skill_root = SKILL_ROOTS.get(source_id)
        if skill_root and skill_root.match(path) and p.suffix.lower() == '.md':
            if p.stem.lower() not in {'license', 'notice', 'changelog', 'third_party_notices'}:
                relative = path[skill_root.match(path).end():]
                add('skills', relative[:-3], read(path), path,
                    'Bundled skill entry or accompanying Markdown guidance.')
        elif source_id in SOURCE_TEMPLATES and SOURCE_TEMPLATES[source_id].match(path):
            label = (p.parts[-3] + '-' + p.stem) if source_id == 'mimo-code' else p.stem
            add('system-prompts', label, read(path), path,
                'Upstream prompt template as authored. Runtime placeholders and conditions are preserved.')
        elif source_id == 'mimo-code' and re.fullmatch(r'packages/cli/src/tool/(?:websearch/)?[^/]+\.txt', path):
            tool_notes(p.stem, read(path), path, 'Upstream tool description template as authored.')
        elif source_id == 'mimo-code' and p.name in {'skill-search.ts', 'mcp-tool-search.ts'} and '/src/tool/' in path:
            code = read(path) or ''
            lines = rf'((?:\s*{JS_STRING}\s*,)+)\s*'
            declarations = re.compile(
                r'(description|MCP_TOOL_USE_DESCRIPTION|DESCRIPTION)(?:\s*:|\s*=)\s*\['
                + lines + r'\]\.join\("\\n"\)'
            )
            for match in declarations.finditer(code):
                fragments = [_string(part[0]) for part in re.finditer(JS_STRING, match[2])]
                if all(fragment is not None for fragment in fragments):
                    tool_notes(p.stem + '-' + match[1], '\n'.join(fragments), path,
                               'Description assembled upstream by joining literal strings. References remain placeholders.')
        elif source_id == 'qwen-code' and path.startswith('packages/core/src/tools/') and p.suffix == '.ts':
            if p.stem.endswith(('.test', '.spec')) or '/__' in path:
                continue
            code = read(path) or ''
            constructor = re.compile(
                r'super\(\s*[\w.]+\.Name,\s*ToolDisplayNames\.\w+,\s*'
                r'(?P<description>' + JS_STRING + r')\s*,\s*Kind\.\w+\s*,'
            )
            for match in constructor.finditer(code):
                tool_notes(p.stem, _string(match['description']), path,
                           'Model-facing description literal from the tool constructor. References remain placeholders.')
        elif source_id == 'grok-build' and '/xai-grok-tools/src/implementations/' in path and p.suffix == '.rs':
            if p.stem.endswith(('_test', '_tests')) or '/tests/' in path:
                continue
            code = read(path) or ''
            tool_label = p.parent.name if p.stem == 'mod' else p.stem
            returned = re.compile(
                r'fn description_template\(&self\) -> &str \{\s*'
                r'(?:r(\#*)"(.*?)"\1|("(?:\\.|[^"\\])*"))\s*\}', re.S,
            )
            for match in returned.finditer(code):
                description = match[2] if match[2] is not None else _string(match[3])
                tool_notes(tool_label, description, path,
                           'Direct model-facing description template returned by the tool.')
            for match in re.finditer(
                r'(?m)^\s*(?:pub(?:\([^\n]*\))? )?const (\w*DESCRIPTION\w*): &str = '
                r'r(\#*)"(.*?)"\2\s*;', code, re.S,
            ):
                variant = p.parent.name if p.stem == 'mod' else p.stem
                tool_notes(variant + '-' + match[1], match[3], path,
                           'Model-facing description constant. MiniJinja template expressions are preserved.')
        elif source_id == 'deepseek-harness' and re.fullmatch(
            r'packages/bundle/(?:web-app|headless|acp-app|sdk-app)/cordis\.patch\.yml', path
        ):
            profile = read(path) or ''
            match = re.search(r'^    personaPrefix: >-\n      ([^\n]+)\n\n', profile, re.M)
            if match:
                add('system-prompts', p.parent.name + '-persona', match[1], path,
                    'Upstream deployment persona fragment. Model name is resolved by the harness.')
        elif source_id == 'deepseek-harness' and re.fullmatch(
            r'snapshots/session/(?:text-turn|web-fetch)/tool-schemas\.expected\.json', path
        ):
            schema = read(path)
            if schema:
                for tool in json.loads(schema)['initial']:
                    description = tool.get('description')
                    if not isinstance(description, str) or not description.strip():
                        continue
                    properties = tool.get('parameters', {}).get('properties', {})
                    fields = [
                        f'- `{key}` — {field["description"]}'
                        for key, field in properties.items() if isinstance(field.get('description'), str)
                    ]
                    text = description
                    if fields:
                        text += '\n\n## Parameters\n\n' + '\n'.join(fields)
                    tool_notes(p.parent.name + '-' + tool['name'], text, path,
                               'Tool description and parameter guidance from the initial schema of the named upstream replay.')

    if source_id == 'qwen-code':
        path = 'packages/core/src/core/prompts.ts'
        code = read(path) or ''
        names_to_find = ('getCompressionPrompt', 'getProjectSummaryPrompt', 'getPlanModeSystemReminder',
                         'getManualPlanExitSystemReminder', 'getArenaSystemReminder')
        for name in names_to_find:
            pattern = rf'export function {name}\([^\n]*\): string \{{\s*return ({JS_STRING})\s*;'
            match = re.search(pattern, code)
            if match:
                add('system-prompts', name, _string(match[1]), path,
                    'Prompt body from a direct upstream string template. Runtime expressions are preserved.')
    return records
