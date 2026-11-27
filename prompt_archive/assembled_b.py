"""Preserve the verified order of upstream system-prompt layers."""

from __future__ import annotations

from collections.abc import Callable
import re

from .scenarios_b import deepseek_scenarios
from .scenarios_qwen import qwen_base_prompt_scenarios
from .markdown_c import JS_STRING, _decode_js


def _read(read_blob: Callable[[str], bytes | None], path: str) -> str:
    return (read_blob(path) or b'').decode('utf-8')


def _verified(read_blob, path, markers):
    text = _read(read_blob, path)
    offset = 0
    for marker in markers:
        start = text.find(marker, offset)
        if start < 0:
            raise ValueError(f'Prompt assembly evidence changed in {path}: {marker}')
        offset = start + len(marker)
    return text


def _record(name, sections, source_path, description, evidence_paths, model=None):
    record = {
        'category': 'assembled-system-prompts',
        'name': name,
        'text': (sections[0] if len(sections) == 1 else
                 '\n\n'.join(section.strip('\n') for section in sections if section) + '\n'),
        'source_path': source_path,
        'description': description,
        'evidence_paths': list(dict.fromkeys(evidence_paths)),
    }
    if model is not None:
        record['model'] = model
    return record


def _qwen(read_blob):
    client = 'packages/core/src/core/client.ts'
    builder = 'packages/core/src/core/prompts.ts'
    media = 'packages/core/src/omni/media-guidance.ts'
    _verified(read_blob, client, (
        'const stableLayers = {', 'base,', 'mediaGuidance: buildOmniMediaGuidanceSection(this.config)',
        'contextFiles: this.config.getUserMemory()', 'appendPrompt: this.config.getAppendSystemPrompt()',
        'return assembleSystemPrompt({', 'autoMemory: this.config.getAutoMemoryPrompt()',
    ))
    _verified(read_blob, builder, (
        'export function assembleSystemPrompt', 'layers.base +', 'layers.mediaGuidance', 'layers.contextFiles',
        'layers.appendPrompt', 'layers.autoMemory',
    ))
    media_source = _read(read_blob, media)
    media_template = re.search(
        r'return `(# Media Delivery \(Progressive Understanding\)(?:\\`|[^`\\])*)`;', media_source,
    )
    media_text = media_template[1].replace(r'\`', '`') if media_template else '{{ mediaGuidance }}'
    cases = qwen_base_prompt_scenarios(read_blob)
    if len(cases) != 4:
        raise ValueError('Qwen base snapshots changed or are missing. Review all four assembly cases.')
    return [
        _record(case['id'] + '-assembly', (
            '> Assembly template with a base from the upstream unit snapshot. Each optional '
            'layer below is separated by `---` when present. Braces mark unresolved runtime input.',
            case['content'].decode('utf-8'),
            '---\n\n<!-- Optional omni media guidance -->\n\n' + media_text,
            '---\n\n<!-- Context files loaded by the session -->\n\n{{ contextFiles }}',
            '---\n\n<!-- Configured append prompt -->\n\n{{ appendPrompt }}',
            '---\n\n<!-- Managed auto-memory, when active -->\n\n{{ autoMemory }}',
        ), case['source_path'],
            'Main-session assembly using a reviewed base unit snapshot. Runtime layers are shown in source order. '
            + 'Base conditions include ' + ', '.join(case['conditions']) + '.',
            [*case['evidence_paths'], media], case.get('model'))
        for case in cases
    ]


def _deepseek(read_blob):
    assembly = 'packages/core/system-prompt/src/index.ts'
    admission = 'packages/core/system-prompt/src/admission.ts'
    _verified(read_blob, assembly, (
        'sections: [...transformed.sections].sort(comparePromptSections)',
        'presentation.sections = [completeSection]', 'presentation.sections.map',
        'interpolate(section, presentation.variables', 'assembleSystemAdmission(state, sections)',
    ))
    cases = deepseek_scenarios(read_blob)
    if len(cases) != 2:
        raise ValueError('DeepSeek snapshot evidence changed or is missing. Review both required assembly cases.')
    return [
        _record(case['id'] + '-assembly', (
            case['content'].decode('utf-8'),
        ), case['source_path'],
            f"Initial headless system message from the upstream {case['scenario']} fixture "
            f"with composition {case['composition']}. The harness sorts plugin sections and resolves "
            'variables before admission. A complete section supersedes the normal ordered sections.',
            [*case['evidence_paths'], assembly, admission], case['model'])
        for case in cases
    ]


def _grok(read_blob):
    root = 'crates/codegen/xai-grok-agent'
    context = f'{root}/src/prompt/context.rs'
    builder = f'{root}/src/builder.rs'
    _verified(read_blob, context, (
        'pub fn render_with_renderer', 'PromptMode::Extend =>', 'TemplateOverride::Custom(template)',
        'TemplateOverride::Codex', 'PromptAudience::Subagent', 'let mut prompt = render(base)?',
        'if let Some(body) = &self.prompt_body', 'PromptMode::Full => render(self.prompt_body',
    ))
    records = []
    for mode, filename in (
        ('main', 'prompt.md'), ('codex-override', 'apply_patch_prompt.md'), ('subagent', 'subagent_prompt.md'),
    ):
        path = f'{root}/templates/{filename}'
        template = _read(read_blob, path)
        if not template.strip():
            raise ValueError(f'Grok assembly template missing: {path}')
        records.append(_record('grok-' + mode + '-extend', (
            '> Extend-mode template. MiniJinja resolves the original tool, session and environment variables.',
            template,
            '<!-- Optional rendered agent definition body, appended with a blank line -->\n\n{{ prompt_body }}',
        ), path,
            f'Extend mode with the {mode} base and optional configured body. Full mode renders '
            'the configured body alone. A custom Extend override replaces the built-in base.',
            [context, builder, f'{root}/src/prompt/template.rs']))
    return records


def _mimo(read_blob):
    root = 'packages/cli/src/session'
    llm = f'{root}/llm.ts'
    system = f'{root}/system.ts'
    prompt = f'{root}/prompt.ts'
    code = _verified(read_blob, llm, (
        'function buildMemoryInstructions', 'const replaceAgent',
        'SystemPrompt.agent(input.agent, input.model, input.user.harness)',
        'system.push(buildMemoryInstructions', '"experimental.chat.system.transform"',
        'system.push(...input.system)', 'system.filter((x) => x).join("\\n\\n")',
    ))
    _verified(read_blob, system, (
        'usesCodexMode(harness) ? PROMPT_GPT : PROMPT_DEFAULT', 'agent.prompt ? [agent.prompt] : provider',
    ))
    _verified(read_blob, prompt, ('sys.environment(model)', 'instruction.system()', '...env', '[] : instructions.content'))
    memory = re.search(r'`(# Memory system\n.*?tool calls\.)`,', code, re.S)
    if not memory:
        raise ValueError(f'MiMo memory prompt structure changed: {llm}')
    sections = [memory[1]]
    notes = re.search(r'`(## Notes scratchpad\n.*?memory file\.)`,', code, re.S)
    recall = re.search(r'`(## Active recall protocol\n.*?already record\.)`,', code, re.S)
    if 'const files = [' in code:
        file_block = re.search(r'const files = \[([\s\S]*?)\n  \]\n\n  const sections', code)
        if not file_block:
            raise ValueError(f'MiMo memory files structure changed: {llm}')
        lines = file_block[1].splitlines()
        def line(prefix):
            candidates = [line.strip().rstrip(',') for line in lines if line.strip().startswith('`- ' + prefix)]
            if len(candidates) != 1:
                raise ValueError(f'MiMo memory file entry changed: {prefix}')
            return candidates[0][1:-1].replace(r'\`', '`')
        project = line('Project memory').replace('${memoryFile}', '{{ memoryFile }}')
        checkpoint = line('Session checkpoint').replace('${path.join(sessionMemoryDir, "checkpoint.md")}', '{{ checkpointFile }}')
        task = line('Per-task progress').replace('${path.join(sessionMemoryDir, "tasks", "<id>", "progress.md")}', '{{ taskProgressFile }}')
        global_file = line('Global memory').replace('${globalMemoryFile}', '{{ globalMemoryFile }}')
        global_file = global_file.replace('${checkpointEnabled ? ` Auto-injected into rebuild context under the "# Global memory" header when present.` : ""}',
                                          '{{#if checkpointEnabled}} Auto-injected into rebuild context under the "# Global memory" header when present.{{/if}}')
        files_text = '\n'.join((project, '{{#if checkpointEnabled}}', checkpoint, task, '{{/if}}', global_file))
        sections[0] = sections[0].replace('${files.join("\\n")}', files_text)
        curator = re.search(r'"(The checkpoint writer is the sole curator[^"\n]+)"', code)
        edit = re.search(r'`(## When to edit MEMORY\.md directly[\s\S]*?)`,\n\s*`## Notes scratchpad', code)
        prohibited = re.search(r'`(## What NOT to do[\s\S]*?)`,\n\s*\.\.\.\(checkpointEnabled', code)
        if not curator or not edit or not prohibited:
            raise ValueError(f'MiMo memory guidance structure changed: {llm}')
        sections.append('{{#if checkpointEnabled}}\n' + curator[1] + '\n{{/if}}')
        edit_text = edit[1].replace('${checkpointEnabled ? ", before the next checkpoint" : ""}',
            '{{#if checkpointEnabled}}, before the next checkpoint{{/if}}')
        edit_text = re.sub(r'\$\{\s*checkpointEnabled\s*\?\s*`\n\n(These are exceptions, not the norm\.[\s\S]*?)`\s*:\s*""\s*\}',
            lambda match: '{{#if checkpointEnabled}}\n\n' + match[1] + '{{/if}}', edit_text)
        sections.append(edit_text)
    if notes:
        sections.append(notes[1])
    if 'const files = [' in code:
        prohibition_lines = [_decode_js(item[0]) for item in re.finditer(JS_STRING, prohibited[1])
                             if item[0][1:-1].startswith("- Don't")]
        if len(prohibition_lines) != 3:
            raise ValueError(f'MiMo memory prohibitions changed: {llm}')
        sections.append('## What NOT to do\n\n{{#if checkpointEnabled}}\n' + prohibition_lines[0] +
                        '\n{{/if}}\n' + '\n'.join(prohibition_lines[1:]))
    if recall:
        sections.extend(('{{#if checkpointEnabled}}', recall[1], '{{/if}}'))
    memory_text = '\n\n'.join(sections).replace(r'\`', '`')
    memory_text = memory_text.replace('${checkpointEnabled ? "Four" : "Two"}', '{{#if checkpointEnabled}}Four{{else}}Two{{/if}}')
    memory_text = memory_text.replace('${files.join("\\n")}', '{{ memoryFiles }}')
    memory_text = memory_text.replace('${notesFile}', '{{ notesFile }}')
    memory_text = memory_text.replace(
        '${checkpointEnabled ? " The writer reorganizes structured content at checkpoint time." : ""}',
        '{{#if checkpointEnabled}} The writer reorganizes structured content at checkpoint time.{{/if}}',
    )
    if '${' in memory_text:
        raise ValueError(f'MiMo memory prompt contains new unresolved template branches: {llm}')

    records = []
    for mode, filename in (('default', 'default.txt'), ('codex', 'gpt.txt')):
        path = f'{root}/prompt/{filename}'
        base = _read(read_blob, path)
        if not base.strip():
            raise ValueError(f'MiMo base prompt missing: {path}')
        records.append(_record('mimo-' + mode + '-assembly', (
            '> Main-agent assembly template. Configuration can replace the base. Braces mark unresolved content.',
            base,
            '<!-- Memory instructions for main/peer actors -->',
            memory_text,
            '<!-- The system transform plugin hook can rewrite the assembled base and memory before the tail. -->',
            '<!-- Optional environment and format guidance supplied by the caller -->\n\n{{ environmentAndFormat }}',
            '<!-- Caller instruction files, when enabled -->\n\n{{ instructionFiles }}',
        ), path,
            f'Main-agent system text for the MiMo {mode} harness. Memory file paths and checkpoint branches, '
            'plugin transforms and caller context are resolved at runtime. Subagents can use their own agent prompt.',
            [system, llm, prompt]))
    return records


def extract(source_id, read_blob, paths):
    """Return ordered Markdown prompt templates for known upstream source IDs."""
    adapters = {'qwen-code': _qwen, 'deepseek-harness': _deepseek, 'grok-build': _grok, 'mimo-code': _mimo}
    adapter = adapters.get(source_id)
    return adapter(read_blob) if adapter else []
