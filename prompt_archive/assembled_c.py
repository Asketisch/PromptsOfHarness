"""Reviewed call-chain templates for the MiniMax and Step Code system messages."""

import re

from .markdown_c import JS_EXPRESSION, JS_STRING, _decode_js


MINIMAX_RUNTIME = "packages/local-runtime-v2"
MINIMAX_ASSETS = f"{MINIMAX_RUNTIME}/assets/agents/_v2"
MINIMAX_SERVICE = f"{MINIMAX_RUNTIME}/src/service"
MINIMAX_PREPARATION = f"{MINIMAX_SERVICE}/turn-system/agent-host/preparation"
MINIMAX_CATALOG = f"{MINIMAX_SERVICE}/agent/builtin/catalog.ts"
MINIMAX_PROFILE = f"{MINIMAX_SERVICE}/agent/application/agent-profile.ts"
MINIMAX_BUILD = f"{MINIMAX_PREPARATION}/local-agent-config-builder.ts"
MINIMAX_RULES = f"{MINIMAX_PREPARATION}/desktop-prompt-rules.ts"
MINIMAX_ENV_FACTS = f"{MINIMAX_PREPARATION}/environment-prompt-facts.ts"
HARNESS_PREPARATION = "packages/harness/src/agent-host/preparation"
MINIMAX_COMPOSE = f"{HARNESS_PREPARATION}/system-prompt/compose-system-prompt.ts"
MINIMAX_RUNTIME_RULES = f"{HARNESS_PREPARATION}/system-prompt/runtime-rules.ts"
MINIMAX_ENV_BLOCK = f"{HARNESS_PREPARATION}/system-prompt/environment-block.ts"
MINIMAX_PTC = f"{MINIMAX_ASSETS}/PTC_TOOL_CALLS.md.hbs"
STEP_CLI = "apps/cli/src/main.ts"
STEP_CORE = "packages/coding-agent/src/core/system-prompt.ts"
STEP_APPENDIX = "packages/coding-agent/src/step/system-prompt.ts"
STRING_LINE = re.compile(rf"^[ \t]*({JS_STRING}),[ \t]*$", re.M)


def _read(read_blob, path):
    raw = read_blob(path)
    return raw.decode("utf-8") if raw else ""


def _matched(pattern, text, label, flags=0):
    match = re.search(pattern, text, flags)
    if match is None:
        raise ValueError(f"Unreviewed system prompt evidence: {label}")
    return match[1]


def _literal_lines(array):
    return [_decode_js(match[1]) for match in STRING_LINE.finditer(array)]


def _constant(text, name):
    array = re.search(rf"^export const {name} = \[\n([\s\S]*?)^\]\.join\(", text, re.M)
    if array:
        return "\n".join(_literal_lines(array[1]))
    value = _matched(rf"^export const {name} =\s*({JS_EXPRESSION});", text, name, re.M)
    return _decode_js(value)


def _rendered_env(lines):
    """Keep values dynamic without reproducing the TypeScript expressions."""
    result = []
    for line in lines:
        if "${" in line:
            label = line.split(":", 1)[0]
            key = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
            line = re.sub(r"\$\{.*\}$", "{{" + key + "}}", line)
        result.append(line)
    return "\n".join(result)


def _insert_guidance(text, heading, guidance):
    lines = text.split("\n")
    try:
        index = lines.index(heading) + 1
    except ValueError as exc:
        raise ValueError(f"MiniMax template no longer contains {heading}") from exc
    while index < len(lines) and not lines[index].strip():
        lines.pop(index)
    injected = guidance.split("\n")
    if index < len(lines) and not (injected[-1].startswith("- ") and lines[index].startswith("- ")):
        injected.append("")
    lines[index:index] = injected
    return "\n".join(lines)


def _record(name, text, path, description, evidence):
    return {
        "category": "assembled-system-prompts",
        "name": name,
        "text": text,
        "source_path": path,
        "description": description,
        "evidence_paths": evidence,
    }


def _minimax(read_blob, paths):
    mode_files = {mode: f"{MINIMAX_ASSETS}/{mode}/SYSTEM.md.hbs" for mode in ("tui", "coding", "work")}
    if not set(mode_files.values()).intersection(paths):
        return []
    evidence = [
        MINIMAX_CATALOG, MINIMAX_PROFILE, MINIMAX_BUILD, MINIMAX_RULES, MINIMAX_ENV_FACTS,
        MINIMAX_COMPOSE, MINIMAX_RUNTIME_RULES, MINIMAX_ENV_BLOCK, MINIMAX_PTC,
    ]
    inputs = {path: _read(read_blob, path) for path in evidence}
    anchors = {
        MINIMAX_CATALOG: ("canonical === PRIMARY_AGENT_NAME && usesV2Prompts(input)", "input.surface !== 'task-child'",
                         "includeAllLayer: canonical !== PRIMARY_AGENT_NAME || parts.coreTemplate === undefined"),
        MINIMAX_PROFILE: ("if (!definition.promptSnapshot) return definition;",
                          "catalog.renderPromptSnapshot(input, definition.promptSnapshot)",
                          "systemPrompt: snapshot.systemPrompt"),
        MINIMAX_BUILD: ("staticIdentity = profile", "corePrompt: identityCorePrompt(",
                        "instructionsPreamble: INSTRUCTIONS_CONTEXT_PREAMBLE",
                        "runtimeRules: desktopRuntimeRules(process.platform)",
                        "environment: scope.environment", "memory: layers.memory",
                        "composeSystemPromptSections(", "coordinatorIdentity: isCoordinatorProfile(profile)"),
        MINIMAX_RULES: ("export const INSTRUCTIONS_CONTEXT_PREAMBLE", "export const SYSTEM_REMINDER_DESCRIPTION",
                        "export const TOOL_CALL_PREAMBLE_REMINDER", "export const LANGUAGE_RULES",
                        "export const ENVIRONMENT_RULES", "export const FILE_OPERATION_RULES",
                        "export const WINDOWS_HOST_RULES"),
        MINIMAX_ENV_FACTS: ("export async function collectPromptEnvironment(", "entries: [",
                            "rules: [ENVIRONMENT_RULES],"),
        MINIMAX_COMPOSE: ("composeIdentityPrompt(facts, keep)", "environmentContextBlock(facts.environment)",
                          "instructionsPreamble(facts, globalInstructions || projectInstructions)",
                          "facts.skillsCatalog.trim()", "facts.subagentCatalog?.trim()"),
        MINIMAX_RUNTIME_RULES: ("{ heading: '# Harness', guidance: rules.harness, rule: true }",
                                "heading: '## Response Style'", "heading: '## Preamble messages'",
                                "function insertUnderHeading("),
        MINIMAX_ENV_BLOCK: ("return ['# Environment', ...facts.entries, ...rules].join('\\n');",),
        MINIMAX_PTC: ("# Tool calls in this turn",),
    }
    for path, expected in anchors.items():
        if not all(anchor in inputs[path] for anchor in expected):
            raise ValueError(f"Unreviewed MiniMax composition evidence: {path}")
    entries_array = _matched(r"entries: \[\n([\s\S]*?)^\s*\],", inputs[MINIMAX_ENV_FACTS],
                             "MiniMax environment entries", re.M)
    env_text = "# Environment\n" + _rendered_env(_literal_lines(entries_array))
    rules = inputs[MINIMAX_RULES]
    env_text += "\n\n" + _constant(rules, "ENVIRONMENT_RULES")
    harness = "\n".join([
        "- " + _constant(rules, "SYSTEM_REMINDER_DESCRIPTION"),
        _constant(rules, "FILE_OPERATION_RULES"),
        "{{#if windows}}", _constant(rules, "WINDOWS_HOST_RULES"), "{{/if}}",
    ])
    sources = []
    for mode, path in mode_files.items():
        template = _read(read_blob, path)
        placeholder = '{{{lookup (lookup @root "ptc") "section"}}}'
        if template.count(placeholder) != 1:
            raise ValueError(f"Unreviewed MiniMax PTC template insertion: {path}")
        text = template.replace(placeholder, inputs[MINIMAX_PTC].strip())
        for heading, guidance in (
            ("# Harness", harness),
            ("## Response Style", _constant(rules, "LANGUAGE_RULES")),
            ("## Preamble messages", _constant(rules, "TOOL_CALL_PREAMBLE_REMINDER")),
        ):
            text = _insert_guidance(text, heading, guidance)
        text = "\n\n".join([
            text.strip(),
            "{{#if additional-system-prompt}}\n{{additional-system-prompt}}\n{{/if}}",
            "{{#if global-or-project-instructions}}\n" + _constant(rules, "INSTRUCTIONS_CONTEXT_PREAMBLE")
            + "\n\n{{global-instructions}}\n\n{{project-instructions}}\n{{/if}}",
            env_text,
            "{{memory-blocks}}",
            "{{skill-catalog}}",
        ])
        sources.append(_record(
            f"minimax-v2-{mode}-interactive", text, path,
            f"MiniMax Code V2 {mode} interactive built-in orchestrator template. compose-system-prompt.ts layers this rendered identity with runtime rules, instruction, environment, memory and catalog layers in order; the bundled prompt is shown with PTC inserted at its conditional call site and guidance from desktop-prompt-rules.ts under its headings. Unresolved placeholders represent runtime context; persona/base identity layers, custom system prompts, delegated child turns and remote asset overrides are outside this branch.",
            evidence,
        ))
    return sources


def _step(read_blob, paths):
    if STEP_CORE not in paths:
        return []
    cli, core, appendix = (_read(read_blob, path) for path in (STEP_CLI, STEP_CORE, STEP_APPENDIX))
    for anchor in ("includeDocumentation: false", "promptAppendix: buildStepSystemPromptAppendix"):
        if anchor not in cli:
            raise ValueError("Unreviewed Step CLI prompt composition")
    intro = _decode_js(_matched(rf"\bintroduction:\s*({JS_STRING})(?=\s*,)", cli, "Step introduction"))
    main = _matched(r"let prompt = `(\$\{introduction\}[\s\S]*?)\n\n\$\{\n", core, "Step main prompt")
    main = main.replace("${introduction}", intro).replace("${toolsList}", "{{available-tool-snippets}}")
    guidelines = [m[1] for m in re.finditer(rf"addGuideline\(({JS_STRING})\)", core)]
    if len(guidelines) != 5:
        raise ValueError("Unreviewed Step guideline order")
    shell_lines = _decode_js(guidelines[0]), _decode_js(guidelines[1]), _decode_js(guidelines[2])
    guideline_text = "\n".join([
        "{{#if only-shell-file-operations}}", "{{#if bash-and-powershell}}", "- " + shell_lines[0],
        "{{else if powershell}}", "- " + shell_lines[1], "{{else}}", "- " + shell_lines[2],
        "{{/if}}", "{{/if}}", "{{tool-provided-guidelines}}",
        *["- " + _decode_js(value) for value in guidelines[3:]],
    ])
    main = main.replace("${guidelines}", guideline_text)
    context = _matched(r"// Append project context files\n(\tif \(contextFiles\.length > 0\) \{[\s\S]*?)\n\n\t// Append skills", core, "Step context")
    context_parts = [_decode_js(m[1]) for m in re.finditer(rf"prompt \+= ({JS_STRING});", context)]
    if len(context_parts) != 4:
        raise ValueError("Unreviewed Step project context sections")
    context_parts[2] = context_parts[2].replace("${filePath}", "{{instruction-file-path}}").replace("${content}", "{{instruction-content}}")
    context_parts[2] = "{{#each project-instruction-files}}\n" + context_parts[2] + "{{/each}}\n"
    env = _matched(r"const lines = \[\n([\s\S]*?)^\t\];", appendix, "Step environment", re.M)
    sections = _matched(r"const sections = \[\n([\s\S]*?)^\t\];", appendix, "Step appendix order", re.M)
    branch_conditions = {
        "planModeSection": ('active.has("exit_plan_mode")', "exit-plan-mode-tool-active"),
        "taskTrackingSection": ('active.has("task_create")', "task-create-tool-active"),
        "coordinationSection": (
            'hasAnyTool(active, ["workflow", "cron_create", "create_goal", "subagent"])',
            "any-workflow-cron-create-goal-or-subagent-tool-active",
        ),
        "cronSection": (
            'hasAnyTool(active, ["cron_create", "cron_list", "cron_delete"])',
            "any-cron-tool-active",
        ),
        "goalSection": (
            'hasAnyTool(active, ["create_goal", "get_goal", "update_goal"])',
            "any-goal-tool-active",
        ),
        "workflowSection": ('active.has("workflow")', "workflow-tool-active"),
        "frontendSection": ("hasBrowserTool", "screenshot-playwright-browser-or-puppeteer-tool-active"),
    }
    known_sections = {}
    for match in re.finditer(
        r"^\tconst (\w+Section) = ([^\n]*)\n\t\t\? \[\n([\s\S]*?)^\t\t\t\]\n\t\t: \[\];",
        appendix, re.M,
    ):
        key, condition, body = match.groups()
        if key not in branch_conditions or condition != branch_conditions[key][0]:
            raise ValueError(f"Unreviewed Step appendix condition: {key}")
        known_sections[key] = "\n".join(_literal_lines(body))
    rendered = []
    for line in sections.splitlines():
        value = STRING_LINE.fullmatch(line)
        if value:
            rendered.append(_decode_js(value[1]))
        elif line.strip() == "buildEnvironmentSection(context, operatingMode),":
            rendered.append(_rendered_env(_literal_lines(env)))
        elif branch := re.fullmatch(r"\s*\.\.\.(\w+Section),", line):
            key = branch[1]
            if key not in known_sections:
                raise ValueError(f"Unreviewed Step appendix branch: {key}")
            condition = branch_conditions[key][1]
            rendered.append(f"{{{{#if {condition}}}}}\n{known_sections[key]}\n{{{{/if}}}}")
        elif line.strip():
            raise ValueError("Unreviewed Step appendix array expression")
    optional = [
        _decode_js(match[1])
        for match in re.finditer(rf"sections\.push\(\s*({JS_STRING}),?\s*\);", appendix)
    ]
    if len(optional) != 4:
        raise ValueError("Unreviewed conditional Step appendix sections")
    for condition, value in zip(("write-and-run-command-tools", "write-or-execute", "no-inspection-or-mutation-tools", "read-only-inspection"), optional):
        rendered.append(f"{{{{#if {condition}}}}}\n{value}\n{{{{/if}}}}")
    rules = _matched(r"^const TOOL_RULES:[^\n]*= \{\n([\s\S]*?)^\};", appendix, "Step tool guidance", re.M)
    tool_lines = []
    for match in re.finditer(rf"^[ \t]*(\w+):\s*({JS_STRING}),", rules, re.M):
        tool_lines.append(f"{{{{#if tool-{match[1]}}}}}\n- {match[1]}: {_decode_js(match[2])}\n{{{{/if}}}}")
    rendered.append("\n".join(["{{#if any-tool-selection-rules}}", "Tool selection:", *tool_lines, "{{/if}}"]))
    text = "\n\n".join([
        main,
        "{{#if append-system-prompt}}\n{{append-system-prompt}}\n{{/if}}",
        "{{#if project-instruction-files}}\n" + "".join(context_parts).strip() + "\n{{/if}}",
        "{{#if readable-skills}}\n{{skill-instructions}}\n{{/if}}",
        *rendered,
        "Current working directory: {{working-directory}}",
    ])
    return [_record(
        "stepcode-cli-default", text, STEP_CORE,
        "StepCode CLI default branch without a user-supplied custom prompt. Product introduction, optional project context and skills, Step appendix and cwd are in call order. Curly-brace conditions and environment placeholders describe runtime branches.",
        [STEP_CLI, STEP_APPENDIX],
    )]


def extract(source_id, read_blob, paths):
    """Return assembled templates only when upstream call-chain evidence is available."""
    if source_id == "minimax-code":
        return _minimax(read_blob, paths)
    if source_id == "step-code":
        return _step(read_blob, paths)
    # Third-party archives provide full snapshots and isolated components, but
    # do not establish which components are selected or their construction order.
    return []
