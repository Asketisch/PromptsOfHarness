"""Generate per-harness `assembly.md` injection specs and observed MCP protocol summaries."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import PurePosixPath
import re

from .common import dump_frontmatter, read_utf8


Reader = Callable[[str], bytes | None]


@dataclass(frozen=True)
class SlotSpec:
    slot: str
    channel: str
    loading: str
    source_dir: str
    notes: str


@dataclass(frozen=True)
class HarnessAssemblySpec:
    message_role: str
    cache_boundary: str
    tools_injection: str
    mcp_injection: str
    skill_injection: str
    subagent_injection: str
    evidence_paths: tuple[str, ...]
    slots: tuple[SlotSpec, ...]


def _std_slots(role: str, tools_ch: str, tools_load: str, mcp_note: str, sub_note: str, skill_note: str) -> tuple[SlotSpec, ...]:
    return (
        SlotSpec('system_prompt', role, 'eager (session start / prefix cached)', 'system-prompts', 'Core instructions & persona/environment layers'),
        SlotSpec('subagents', 'system-or-task-tool', 'metadata eager; child prompt lazy on spawn', 'subagents', sub_note),
        SlotSpec('mcp_instructions', 'system-section-or-tool', 'dynamic per connected MCP server', 'mcp', mcp_note),
        SlotSpec('skills_catalog', 'system-or-reminder', 'name+description catalog eager; SKILL.md lazy on trigger', 'skills', skill_note),
        SlotSpec('tools', tools_ch, tools_load, 'tools', 'Function definitions & parameter schemas'),
    )


HARNESS_SPECS: dict[str, HarnessAssemblySpec] = {
    'codex': HarnessAssemblySpec(
        message_role='developer',
        cache_boundary='Base `developer` instructions + tool schemas form cached prefix; turn-level environment/permissions appended separately.',
        tools_injection='Responses API `tools` JSON array (`ResponsesApiTool` / `ToolSpec::Function`), strict/defer flags controlled by `spec_plan.rs`.',
        mcp_injection='MCP server tools + `list_mcp_resources` / `list_mcp_resource_templates` / `read_mcp_resource`; `apps` connector gateway via `ToolSearch`.',
        skill_injection='`codex-rs/ext/skills` discovers repo/user/bundled skills; injects compact catalog (`catalog_prompt.rs`) and loads `SKILL.md` on explicit/implicit trigger.',
        subagent_injection='Built-in roles (`default`, `explorer`, `worker`, archived `awaiter`) defined in `agent/role.rs` + `assets/agent/builtins/*.toml`; spawned via `spawn_agent`.',
        evidence_paths=('codex-rs/core/src/session/mod.rs', 'codex-rs/core/src/tools/spec_plan.rs', 'codex-rs/ext/skills/src/catalog_prompt.rs', 'codex-rs/core/src/agent/role.rs'),
        slots=_std_slots(
            'developer', 'responses-api-tools', 'eager (cached prefix) + ToolSearch deferred',
            'MCP tools merged into Responses API tool list + resource read tools',
            'Built-in roles (`explorer`, `worker`, archived `awaiter`) advertised via spawn tool',
            'Skill catalog rendered via `catalog_prompt.rs`',
        ),
    ),
    'zcode': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='3 `system` messages built by `ContextBuilder` (`cli-prefix`, cache-stable `identity+security+harness`, dynamic/reminders).',
        tools_injection='JSON Schema array built via `@zcode/contracts` (`toToolJsonSchema`) + `ToolSearch` / `DeferredToolCall` lazy loading.',
        mcp_injection='Per-agent scoped MCP server config (`subagent/mcp-config.ts`), `wait-for-mcp-servers`, and dynamic MCP tool naming.',
        skill_injection='`skills/listing.ts` builds session skill catalog injected incrementally via `context/sections/skills.ts` reminder; `Skill` tool loads full body.',
        subagent_injection='`subagent/profile.ts` normalizes `general-purpose` (`*`) and `Explore` (direct vs embeddedSearch tool allowlist); `formatAgentProfilesForPrompt` advertises types.',
        evidence_paths=('apps/zcode-cli/packages/core/src/context/builder.ts', 'apps/zcode-cli/packages/core/src/subagent/profile.ts', 'apps/zcode-cli/packages/core/src/subagent/mcp-config.ts', 'apps/zcode-cli/packages/core/src/skills/listing.ts'),
        slots=_std_slots(
            'system[0..2]', 'api-tools-array + DeferredToolCall', 'eager core tools + deferred via ToolSearch',
            'MCP servers normalized per workspace/subagent policy',
            '`formatAgentProfilesForPrompt` injected into `Agent` tool description',
            'Incremental skill listing reminder; `Skill` tool reads `SKILL.md`',
        ),
    ),
    'gemini-cli': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`client.ts` builds core system instruction via `getCoreSystemPrompt`, appended by dynamic user memory / IDE context.',
        tools_injection='`@google/genai` `FunctionDeclaration` (`parametersJsonSchema`) selected per model family (`gemini-3` vs `default-legacy`).',
        mcp_injection='Discovered MCP tools (`mcp-tool.ts`) + `getMCPServerPrompts` (`prompts/mcp-prompts.ts`) + `list_mcp_resources` / `read_mcp_resource`.',
        skill_injection='`skillLoader.ts` / `skillManager.ts` registers `<available_skills>` metadata; `activate_skill` tool returns `<activated_skill>` instructions.',
        subagent_injection='`LocalAgentDefinition` (`codebase_investigator`, `generalist`, `cli_help`, `browser_agent`) invoked via `delegate_to_agent` with Zod `outputConfig`.',
        evidence_paths=('packages/core/src/core/prompts.ts', 'packages/core/src/tools/definitions/coreTools.ts', 'packages/core/src/prompts/mcp-prompts.ts', 'packages/core/src/skills/skillManager.ts'),
        slots=_std_slots(
            'systemInstruction', 'genai-function-declarations', 'eager per model family + deferred',
            'Discovered MCP tools + server prompts (`mcp-prompts.ts`)',
            'Subagent registry (`codebase_investigator`, `generalist`, etc.) exposed to delegate tool',
            '`<available_skills>` summary in system/context; `activate_skill` loads full `SKILL.md`',
        ),
    ),
    'kimi-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`profile-shared.ts` interpolates `${role_additional}`, `${coding_section}`, `${delivering_work_section}`, `${agents_section}`, `# Skills`.',
        tools_injection='Zod `*InputSchema` converted via `toInputJsonSchema`; optional conditional Markdown overlays (`agent-background-enabled.md`).',
        mcp_injection='`Agent`/`Coder` profiles grant `mcp__*` wildcard; `Explore` omits `mcp__*` to stay fast & read-only.',
        skill_injection='`skillCatalog.ts` populates `${skills}` inside `# Skills` section; `Skill` tool activates bundled/project skills.',
        subagent_injection='Registered via `registerAgentProfile` (`agent`, `coder`, `explore`); spawns apply `TASK_AGENT_ROLE_PREFIX` + role overlay.',
        evidence_paths=('packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts', 'packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts', 'packages/agent-core-v2/src/features/skill/prompt.ts'),
        slots=_std_slots(
            'system', 'api-tools-array', 'eager filtered per AgentProfile (`AGENT_TOOLS` / `EXPLORE_TOOLS`)',
            'Granted via `mcp__*` tool pattern in writable profiles',
            '`profiles.ts` registers `coder` and read-only `explore`',
            '`# Skills` section prose + `${skills}` list; `Skill` tool loads content',
        ),
    ),
    'qwen-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`prompt-context-order.ts` + `assembleSystemPrompt` joins `base` + `mediaGuidance` + `contextFiles` + `appendPrompt` + `autoMemory`.',
        tools_injection='`BaseDeclarativeTool` parameter JSON schemas; supports native FC, XML (`qwen3-coder`), JSON (`qwen-vl`), or Gemma 4 formats.',
        mcp_injection='`mcp-tool.ts` + `read-mcp-resource.ts` + deferred `tool_search` / `tool_call` bridge for large MCP/computer-use surfaces.',
        skill_injection='`skill-manager.ts` discovers bundled/project skills; `skill` tool loads instructions while `review-agent` intentionally omits `skill` to save catalogue tokens.',
        subagent_injection='`BuiltinAgentRegistry` (`general-purpose`, `Explore`, `statusline-setup`, `review-agent`, `claude-code`, `codex`).',
        evidence_paths=('packages/core/src/core/prompt-context-order.ts', 'packages/core/src/core/client.ts', 'packages/core/src/subagents/builtin-agents.ts', 'packages/core/src/skills/skill-manager.ts'),
        slots=_std_slots(
            'system', 'api-tools-or-model-call-format', 'eager + deferred (`tool_search` + `tool_call`)',
            'Dynamic MCP tools + `read_mcp_resource`',
            '`AgentTool` injects `BuiltinAgentRegistry` descriptions; `Explore`/`review-agent` use closed allowlists',
            'Bundled skills catalog injected on startup (when `Skill` tool is enabled)',
        ),
    ),
    'deepseek-harness': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='Cordis plugin registry sorts `systemPrompt.section({ order })` slices and interpolates variables before request admission (`index.ts`).',
        tools_injection='`defineTool({ name, description, parameters, output })` per Cordis plugin, serialized dynamically per step.',
        mcp_injection='Plugged MCP bundles register dynamic tools and `tool-*` prompt sections via `ctx.systemPrompt`.',
        skill_injection='`tool-skill` + `session-controller/src/skill-catalog.ts` expose active preset/connector skills and references on demand.',
        subagent_injection='`ctx.subagents` providers (`spawn`, `acp`) with `delegationDepth`, `ToolRestriction`, and `structured_output` JSON Schema validation.',
        evidence_paths=('packages/core/system-prompt/src/index.ts', 'packages/subagent/tool-subagent/src/index.ts', 'packages/skill/tool-skill/src/index.ts'),
        slots=_std_slots(
            'system', 'plugin-registry-tools', 'dynamic scoped plugin registration (`defineTool`)',
            'MCP servers mounted as scoped Cordis plugins',
            '`tool-subagent` delegates with inherited/restricted tools and depth limits',
            'Skill catalog plugin exposes metadata; `skill` tool loads `SKILL.md`',
        ),
    ),
    'grok-build': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`context.rs` renders MiniJinja `PromptMode::Extend` (built-in base + optional body) or `Full` with `TemplateOverride` (Custom/Codex).',
        tools_injection='`xai-grok-tools` + `tool_list.rs` selects toolset (`grok_build`, `concise`, `hashline`, `opencode`) and resolves `${{ tools.by_kind.* }}` names.',
        mcp_injection='Dynamic MCP bridge renders MCP tool namespaces alongside built-in Rust tool specs.',
        skill_injection='`prompt/skills.rs` discovers worktree/user/plugin skills and renders skill metadata block into MiniJinja context.',
        subagent_injection='`BuiltinSubagent` (`general-purpose`, `explore`, `plan`) rendered via `subagent_prompt.md` + `ToolKind` filtering.',
        evidence_paths=('crates/codegen/xai-grok-agent/src/prompt/context.rs', 'crates/codegen/xai-grok-agent/src/tool_list.rs', 'crates/codegen/xai-grok-agent/src/prompt/skills.rs', 'crates/common/xai-tool-types/src/task.rs'),
        slots=_std_slots(
            'system', 'api-tools-with-toolset-routing', 'eager filtered by mode/audience (`tool_list.rs`)',
            'Dynamic MCP tools bridged into session `ToolRegistry`',
            '`task` tool description injects `BUILTIN_SUBAGENTS` (`tools.by_kind.*`)',
            '`prompt/skills.rs` injects skill list into template context',
        ),
    ),
    'mimo-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`llm.ts` joins `[base(default|gpt), buildMemoryInstructions, env/format, instructionFiles]` after `experimental.chat.system.transform`.',
        tools_injection='Vercel AI SDK / provider schemas built from Zod `parameters` + imported `.txt`/`.gpt.txt`; deferred discovery via `skill_search` / `mcp_tool_search`.',
        mcp_injection='`mcp-tool-search.ts` (`MCP_TOOL_USE_DESCRIPTION`) supports deferred discovery and execution of connected MCP tools.',
        skill_injection='`skill/builtin/.bundle` + repository skills indexed into dynamic catalog (`skill-catalog`); `skill` tool loads body & companion scripts.',
        subagent_injection='`agent/agent.ts` registry defines primary (`build`, `max`, `plan`) and subagents (`general`, `explore`, `title`, `summary`, `compaction`, `checkpoint-writer`).',
        evidence_paths=('packages/cli/src/session/llm.ts', 'packages/cli/src/session/system.ts', 'packages/cli/src/agent/agent.ts', 'packages/cli/src/tool/mcp-tool-search.ts'),
        slots=_std_slots(
            'system', 'provider-tool-schemas + mcp-tool-search', 'eager core tools + deferred MCP via `mcp_tool_search`',
            'Deferred/on-demand discovery via `mcp-tool-search`',
            '`agent.ts` enforces `permission` & `hardPermission` per subagent',
            'Bundled `.bundle` skills listed in catalog; `skill` tool activates on demand',
        ),
    ),
    'minimax-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`local-agent-config-builder.ts` builds `SystemPromptFacts`; `compose-system-prompt.ts` orders identity (`_v2/*/SYSTEM.md.hbs` with runtime rules inserted), instructions, environment, memory blocks, and `catalog`.',
        tools_injection='TypeBox / pi-mono tools + Programmatic Tool Calling (`PTC_TOOL_CALLS.md.hbs`) conditionally injected at `@root.ptc.section`.',
        mcp_injection='`runtime-tools.ts` classifies MCP tools as `builtin-matrix` (eager) vs `configured` (eligible for defer via `mcp_invoke`).',
        skill_injection='Built-in `mavis/skills` & `local-runtime/assets/skills` indexed into `facts.skillsCatalog` and read via `read` / skill helpers.',
        subagent_injection='`builtin-agents.json` registers `mavis`, `explore`, `worker`, `verifier`; each subagent owns `agent.md` allowlist + `system-prompt.md.hbs`.',
        evidence_paths=('packages/local-runtime-v2/src/service/turn-system/agent-host/preparation/local-agent-config-builder.ts', 'packages/harness/src/agent-host/preparation/system-prompt/compose-system-prompt.ts', 'packages/local-runtime-v2/assets/agents/builtin-agents.json', 'packages/local-runtime-v2/src/service/mcp/tools/runtime-tools.ts'),
        slots=_std_slots(
            'system', 'api-tools + optional PTC inline block', 'eager builtin tools + deferred configured MCP (`mcp_invoke`)',
            '`builtin-matrix` eager vs `configured` deferred (`runtime-tools.ts`)',
            '`builtin-agents.json` loads per-agent `agent.md` tool filter & prompt',
            'Skill catalog composed as a late layer (`facts.skillsCatalog`)',
        ),
    ),
    'step-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`core/system-prompt.ts` concatenates `[introduction, availableTools, guidelines, appendPrompt, project_context, skills, stepAppendix, cwd]`.',
        tools_injection='TypeBox `Type.Object(...)` schemas + `TOOL_RULES[<tool>]` conditional appendix injected only when that tool is active.',
        mcp_injection='`mcp-environment.ts` resolves allowlisted env vars & Step OAuth/API key fallback before mounting plugin MCP servers.',
        skill_injection='`core/skills.ts` formats `<available_skills>` XML/Markdown entries into main prompt (`{{#if readable-skills}}`); read via `read_file`.',
        subagent_injection='`step-subagent-agents.ts` registers `general`, `explore`, `review`, `planner` and advertises capabilities in `subagent` tool description.',
        evidence_paths=('packages/coding-agent/src/core/system-prompt.ts', 'packages/coding-agent/src/step/system-prompt.ts', 'packages/coding-agent/src/features/step-subagent-agents.ts', 'packages/coding-agent/src/step/mcp-environment.ts'),
        slots=_std_slots(
            'system', 'typebox-tool-schemas + TOOL_RULES', 'eager per `tool-profile.ts`',
            '`mcp-environment.ts` isolates credentials & mounts server tools',
            '`step-subagent-agents.ts` (`general`, `explore`, `review`, `planner`)',
            '`core/skills.ts` injects readable skills section in core prompt builder',
        ),
    ),
    'mistral-vibe': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='`vibe/app_server/_runtime.py` builds one `system` message: product prompt variant -> client-surface block -> Rust core guidance/sections -> project context -> AGENTS.md docs; tool schemas travel beside it.',
        tools_injection='Pydantic argument models rendered as JSON Schema by `BaseTool.get_parameters()`; model-visible description comes from the sibling `prompts/<tool>.md` file, falling back to the class-level `description`.',
        mcp_injection='MCP servers are configured in the host config (`MCPServer` = stdio/http/streamable-http + `MCPOAuth`); `MCPRegistry` discovers them and builds proxy tool classes named `<alias>_<tool>`. No MCP system-prompt fragment exists.',
        skill_injection='`SkillManager` discovers `<dir>/<name>/SKILL.md`; the Rust core renders `## Available Skills` plus a `## Skill catalog` of name/description pairs, and the `skill` tool loads the body on demand.',
        subagent_injection='`BUILTIN_AGENTS` in `vibe/core/agents/models.py` defines `default` and the read-only `explore` subagent; the `task` tool spawns `explore` by default.',
        evidence_paths=(
            'vibe/app_server/_runtime.py',
            'vibe/app_server/_surface_instructions.py',
            'vibe/core/prompts/__init__.py',
            'vibe/core/tools/base.py',
            'vibe/core/tools/mcp/registry.py',
            'vibe/core/skills/manager.py',
            'vibe/core/agents/models.py',
            'harness/core/src/core/prompt/default_prompts.json',
        ),
        slots=_std_slots(
            'system', 'pydantic-json-schema tool schemas', 'eager per session (tool set resolved at startup)',
            'MCP proxy tools `<alias>_<tool>`; per-server `prompt` field appended as a hint, no MCP prompt section',
            'Built-in `explore` subagent advertised through the `task` tool and the agent catalog',
            'Rust core renders `## Available Skills` + `## Skill catalog`; `skill` tool loads `SKILL.md`',
        ),
    ),
    'claude-code': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='Third-party snapshot: single long `system` prompt embeds `## Agents`, `## MCP Server Instructions`, `## Skills`, auto-mode note, date, then `# Tools` XML/JSONSchema definitions.',
        tools_injection='Snapshot captures Anthropic `<antml:function_calls>` + JSONSchema blocks inside `# Tools` (`<!-- slot: tools -->`), paired with `ToolSearch` deferred loading.',
        mcp_injection='`## MCP Server Instructions` (`<!-- slot: mcp_instructions -->`) + `mcp__<server>__<tool>` schemas inside `# Tools` (many deferred via `ToolSearch`).',
        skill_injection='`## Skills` (`<!-- slot: skills_catalog -->`) lists `skill_name: trigger description`; `Skill` tool loads full `SKILL.md`.',
        subagent_injection='`## Agents` (`<!-- slot: subagents -->`) advertises `agents/*.md` summaries + tool allow/disallow lists; `Agent` tool spawns isolated child loop.',
        evidence_paths=('Anthropic/claude-code/claude-code-opus-5.5.md',),
        slots=_std_slots(
            'system', 'inline-# Tools-JSONSchema / API tools', 'eager core tools + deferred MCP via `ToolSearch`',
            'Per-server instructions in `## MCP Server Instructions` + `mcp__*` tool schemas',
            '`## Agents` summary list in system prompt; `agents/*.md` defines prompt & tool policy',
            '`## Skills` trigger list in system prompt; `Skill` tool loads `SKILL.md`',
        ),
    ),
    'antigravity': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='Third-party snapshot: `# System Instruction` + Artifact/Scratch guidelines + `<serverName>` MCP sections + `# Tools` JSON declarations.',
        tools_injection='Gemini function declarations (`"name"`, `"parameters"`, JSONSchema) inside `# Tools` (`<!-- slot: tools -->`).',
        mcp_injection='Per-server instruction blocks (`# <serverName>`) injected directly above Subagent/Tools rules.',
        skill_injection='Skills listed under `<skills>` (`SKILL.md` path + description) and read on match via `read_file`.',
        subagent_injection='`invoke_subagent` / `define_subagent` + built-in roles (`self`, `research`, `browser`, `image-generator`) documented in `## Invoking Subagents`.',
        evidence_paths=('Google/antigravity/antigravity-ide.md', 'Google/antigravity/antigravity-cli.md'),
        slots=_std_slots(
            'system', 'genai-json-declarations', 'eager core tools',
            'Per-server `# <server>` instruction sections',
            'Inline `Available subagents` documentation + `invoke_subagent`',
            'Inline `<skills>` metadata table (name, path, description)',
        ),
    ),
    'glm-leaks': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='Third-party snapshot: `# System prompt` followed by `# Tools`, `# Skills`, `# Agents` blocks.',
        tools_injection='JSONSchema blocks inside `# Tools` (`<!-- slot: tools -->`).',
        mcp_injection='MCP/tool search deferred loading when configured.',
        skill_injection='`# Skills` catalog block in snapshot (`<!-- slot: skills_catalog -->`) + `skills/*/SKILL.md`.',
        subagent_injection='`# Agents` block (`<!-- slot: subagents -->`) + `GLM/agents/*.md` (`Explore`, `general-purpose`, `visual-judge`).',
        evidence_paths=('GLM/zcode-desktop.md',),
        slots=_std_slots(
            'system', 'inline-# Tools-JSONSchema', 'eager core tools + ToolSearch',
            'MCP tools via `mcp__*`',
            '`GLM/agents/*.md` + `# Agents` catalog',
            '`# Skills` section + `GLM/skills/*/SKILL.md`',
        ),
    ),
    'grok-bot': HarnessAssemblySpec(
        message_role='system',
        cache_boundary='Third-party snapshot: `# 1. System Prompt` -> `# 2. Subagent and Variant Prompts` -> `# 3. Runtime-Injected Context` -> `# 4. Tools`.',
        tools_injection='Tool sections `## 4.N <Name>` inside `# 4. Tools` (`<!-- slot: tools -->`).',
        mcp_injection='`AddMcpServer` / `AuthenticateMcpServer` manage MCP connections dynamically.',
        skill_injection='`UpdateSkill` + `xAI/grok-bot/skills/*.md`.',
        subagent_injection='`# 2. Subagent and Variant Prompts` (`<!-- slot: subagents -->`) + `SendToAgent` / `CreateAgent`.',
        evidence_paths=('xAI/grok-bot/grok-bot.md',),
        slots=_std_slots(
            'system', 'inline-# 4. Tools', 'eager core + dynamic MCP/connector tools',
            'Managed dynamically via `AddMcpServer` / `AuthenticateMcpServer`',
            'Section `# 2. Subagent and Variant Prompts`',
            '`xAI/grok-bot/skills/*.md`',
        ),
    ),
}


def _default_spec(harness: str, kind: str) -> HarnessAssemblySpec:
    note = 'Third-party snapshot archive' if kind == 'third-party' else 'Harness assembly extracted statically'
    return HarnessAssemblySpec(
        message_role='system',
        cache_boundary=f'{note}; see `system-prompts/` and upstream repository sources.',
        tools_injection='Individual normalized tool Markdown files under `tools/`.',
        mcp_injection='See `mcp/` if captured in upstream sources.',
        skill_injection='See `skills/` for bundled skill definitions and companion scripts.',
        subagent_injection='See `subagents/<agent>/` for paired `prompt.md` and `tool-config.md`.',
        evidence_paths=(),
        slots=_std_slots(
            'system', 'tools', 'per-harness', 'dynamic if configured',
            'per-harness built-in subagents', 'bundled skills catalog + lazy load',
        ),
    )


def render_assembly_doc(
    harness: str,
    vendor: str,
    kind: str,
    repo: str,
    commit: str,
    present_files: set[str],
    records: list[dict],
    *,
    extra_sources: list[dict] | None = None,
) -> dict:
    """Build `assembly.md` describing injection order, caching boundaries, and loading mechanisms."""
    spec = HARNESS_SPECS.get(harness) or _default_spec(harness, kind)
    evidence = [p for p in spec.evidence_paths if p in present_files]
    if not evidence and records:
        evidence = [records[0]['source_path']]

    categories: dict[str, int] = {}
    for rec in records:
        cat = rec.get('category', '')
        if cat and cat != 'root':
            categories[cat] = categories.get(cat, 0) + 1

    fm_slots = [
        {
            'slot': s.slot,
            'channel': s.channel,
            'loading': s.loading,
            'source_dir': s.source_dir,
        }
        for s in spec.slots
    ]
    frontmatter = dump_frontmatter({
        'harness': harness,
        'vendor': vendor,
        'kind': kind,
        'source_repo': repo,
        'commit': commit,
        'message_role': spec.message_role,
        'injection_order': [s.slot for s in spec.slots],
    })
    # Embed structured slot table JSON comment for exact machine parsing by `assembler.py`.
    import json
    slots_comment = '<!-- prompt-archive-assembly-v1:' + json.dumps({
        'harness': harness,
        'message_role': spec.message_role,
        'slots': fm_slots,
    }, ensure_ascii=False, separators=(',', ':')) + ' -->'

    def _short_rev(c: str) -> str:
        return c if c.startswith('npm-') else c[:12]

    source_desc = f'- **Source Kind**: `{kind}` · `{repo}` (`{_short_rev(commit)}`)'
    if extra_sources:
        joined = ', '.join(f'`{s["repo"]}` (`{_short_rev(s["commit"])}`)' for s in extra_sources)
        source_desc += f'\n- **Merged Additional Sources**: {joined}'

    lines = [
        frontmatter,
        '',
        f'# `{vendor} / {harness}` Prompt & Tool Assembly Protocol',
        '',
        source_desc,
        f'- **Primary Instruction Role**: `{spec.message_role}`',
        f'- **Prefix / Cache Boundary**: {spec.cache_boundary}',
        '',
        '## 1. Injection Order Overview',
        '',
        '```mermaid',
        'flowchart TD',
    ]
    for idx, s in enumerate(spec.slots):
        node_id = f'S{idx}'
        label = f'{idx + 1}. {s.slot} [{s.channel}]'
        lines.append(f'    {node_id}["{label}"]')
        if idx > 0:
            lines.append(f'    S{idx - 1} --> {node_id}')
    lines.extend([
        '```',
        '',
        '| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |',
        '| ---: | --- | --- | --- | --- | --- |',
    ])
    for idx, s in enumerate(spec.slots, 1):
        count = categories.get(s.source_dir, 0)
        lines.append(f'| {idx} | `{s.slot}` | `{s.channel}` | {s.loading} | `{s.source_dir}/` ({count}) | {s.notes} |')
    lines.extend([
        '',
        '## 2. Mechanism Breakdown',
        '',
        f'- **Tools Injection**: {spec.tools_injection}',
        f'- **MCP Loading & Server Instructions**: {spec.mcp_injection}',
        f'- **Skills Trigger & Script Layout**: {spec.skill_injection}',
        f'- **Subagents Dispatch & Config**: {spec.subagent_injection}',
        '',
    ])
    if evidence:
        lines.extend(['## 3. Source Evidence Paths', '', *[f'- `{p}`' for p in evidence], ''])
    lines.extend([
        '## 4. Local Preview Command',
        '',
        '```sh',
        f'python3 -m prompt_archive assemble --archive archive --harness {vendor}/{harness}',
        '```',
        '',
        slots_comment,
    ])
    return {
        'category': 'root',
        'name': 'assembly',
        'rel_path': 'assembly.md',
        'text': '\n'.join(lines).rstrip() + '\n',
        'source_path': evidence[0] if evidence else records[0]['source_path'],
        'evidence_paths': evidence,
        'description': '该 Harness 的提示词消息角色、注入顺序、Tool/MCP/Subagent/Skill 加载机制说明。',
    }


def extract_mcp_protocols(source_id: str, read_blob: Reader, paths: list[str]) -> list[dict]:
    """Extract factual MCP protocol & resource docs for official harnesses where source files exist."""
    files = set(paths)
    if source_id == 'zcode' and 'apps/zcode-cli/packages/core/src/subagent/mcp-config.ts' in files:
        p = 'apps/zcode-cli/packages/core/src/subagent/mcp-config.ts'
        return [{
            'category': 'mcp', 'name': 'mcp-protocol', 'rel_path': 'protocol.md',
            'source_path': p,
            'text': '\n'.join([
                '# ZCode MCP Protocol & Subagent Server Scoping',
                '',
                '- Workspace MCP server configs live in host config; subagents reference named servers or sanitized inline configs (`parseAgentMcpServers`).',
                '- Inline definitions from Agent docs cannot forge `source` or `official` fields to bypass workspace trust.',
                '- Model-visible MCP names follow sanitized `mcp__<server>__<tool>` conventions.',
                '',
                f'Evidence: `{p}`',
                '',
            ]),
            'description': 'ZCode MCP 信任边界与子代理命名空间规则。',
        }]
    if source_id == 'minimax-code' and 'packages/local-runtime-v2/src/service/mcp/tools/runtime-tools.ts' in files:
        p = 'packages/local-runtime-v2/src/service/mcp/tools/runtime-tools.ts'
        return [{
            'category': 'mcp', 'name': 'mcp-protocol', 'rel_path': 'protocol.md',
            'source_path': p,
            'text': '\n'.join([
                '# MiniMax MCP Progressive Disclosure & `mcp_invoke`',
                '',
                '- Turn MCP tools originate as `builtin-matrix`, `builtin`, or `configured` (`listMcpRuntimeToolEntriesForTurn`).',
                '- Only `configured` tools are eligible for progressive-disclosure deferral; deferred tools remain callable via `mcp_invoke`.',
                '',
                f'Evidence: `{p}`',
                '',
            ]),
            'description': 'MiniMax MCP 分级延迟加载（progressive disclosure）协议说明。',
        }]
    if source_id == 'step-code' and 'packages/coding-agent/src/step/mcp-environment.ts' in files:
        p = 'packages/coding-agent/src/step/mcp-environment.ts'
        return [{
            'category': 'mcp', 'name': 'mcp-protocol', 'rel_path': 'protocol.md',
            'source_path': p,
            'text': '\n'.join([
                '# Step Code MCP Environment & Credential Resolution',
                '',
                '- Matches MCP SDK `DEFAULT_INHERITED_ENV_VARS` allowlist instead of leaking arbitrary host process environment variables.',
                '- Supplies `STEPFUN_API_KEY` automatically from stored OAuth/API credentials if unset.',
                '',
                f'Evidence: `{p}`',
                '',
            ]),
            'description': 'Step Code MCP 环境变量白名单与凭据注入机制。',
        }]
    if source_id == 'mistral-vibe' and 'vibe/core/tools/mcp/registry.py' in files:
        p = 'vibe/core/tools/mcp/registry.py'
        naming = 'harness/runtimes/python/python/mistralai_vibe_local_harness/vibe/_mcp_naming.py'
        return [{
            'category': 'mcp', 'name': 'mcp-protocol', 'rel_path': 'protocol.md',
            'source_path': p,
            'text': '\n'.join([
                '# Mistral Vibe MCP Protocol & Tool Naming',
                '',
                '- MCP servers are declared in the host config as `MCPServer` (stdio / http / streamable-http) with optional `MCPOAuth`; each entry carries a `name` alias, an optional `prompt` usage hint, and a `disabled` / `disabled_tools` filter.',
                '- `MCPRegistry` resolves authorization, caches the raw remote descriptors (`LegacyMCPDescriptorCache`) and builds one proxy tool class per remote tool.',
                '- Legacy path: the published name is `<alias>_<remote_tool>` and the description is `[<alias>] ` + the remote description + `\\nHint: <server prompt>`.',
                '- Unified Harness path: `mcp_tool_config_name(server_name, remote_name)` yields `<server>_<remote>`; the server `prompt` becomes the whole tool-group description.',
                '- There is no MCP system-prompt fragment. The only MCP mention in the product prompt is the instruction-hierarchy line `Skills / MCP output`, which ranks MCP output below user messages and AGENTS.md.',
                '- `ToolManager._integrate_mcp_async` merges the discovered tools into the session tool set; `suspend_mcp` withdraws a source or a single remote tool.',
                '',
                f'Evidence: `{p}`, `{naming}`',
                '',
            ]),
            'description': 'Mistral Vibe MCP 服务器发现、工具命名与描述拼接协议。',
        }]
    if source_id == 'gemini-cli' and 'packages/core/src/prompts/mcp-prompts.ts' in files:
        p = 'packages/core/src/prompts/mcp-prompts.ts'
        return [{
            'category': 'mcp', 'name': 'mcp-protocol', 'rel_path': 'protocol.md',
            'source_path': p,
            'text': '\n'.join([
                '# Gemini CLI MCP Tools, Prompts & Resources',
                '',
                '- Discovered MCP tools attach via `mcp-tool.ts` (`DiscoveredMCPTool`).',
                '- MCP Prompts discovered by server via `getMCPServerPrompts(config, serverName)` (`mcp-prompts.ts`).',
                '- MCP Resources exposed to the model via `list_mcp_resources` and `read_mcp_resource`.',
                '',
                f'Evidence: `{p}`',
                '',
            ]),
            'description': 'Gemini CLI MCP Tools/Prompts/Resources 加载机制说明。',
        }]
    return []
