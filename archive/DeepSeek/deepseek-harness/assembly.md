---
harness: deepseek-harness
vendor: DeepSeek
kind: official
source_repo: "https://github.com/deepseek-ai/deepseek-harness"
commit: 841f76d3c51966375ebed9b25512ebce4ac02079
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `DeepSeek / deepseek-harness` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/deepseek-ai/deepseek-harness` (`841f76d3c519`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Cordis plugin registry sorts `systemPrompt.section({ order })` slices and interpolates variables before request admission (`index.ts`).

## 1. Injection Order Overview

```mermaid
flowchart TD
    S0["1. system_prompt [system]"]
    S1["2. subagents [system-or-task-tool]"]
    S0 --> S1
    S2["3. mcp_instructions [system-section-or-tool]"]
    S1 --> S2
    S3["4. skills_catalog [system-or-reminder]"]
    S2 --> S3
    S4["5. tools [plugin-registry-tools]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (6) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (2) | `tool-subagent` delegates with inherited/restricted tools and depth limits |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | MCP servers mounted as scoped Cordis plugins |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (51) | Skill catalog plugin exposes metadata; `skill` tool loads `SKILL.md` |
| 5 | `tools` | `plugin-registry-tools` | dynamic scoped plugin registration (`defineTool`) | `tools/` (102) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: `defineTool({ name, description, parameters, output })` per Cordis plugin, serialized dynamically per step.
- **MCP Loading & Server Instructions**: Plugged MCP bundles register dynamic tools and `tool-*` prompt sections via `ctx.systemPrompt`.
- **Skills Trigger & Script Layout**: `tool-skill` + `session-controller/src/skill-catalog.ts` expose active preset/connector skills and references on demand.
- **Subagents Dispatch & Config**: `ctx.subagents` providers (`spawn`, `acp`) with `delegationDepth`, `ToolRestriction`, and `structured_output` JSON Schema validation.

## 3. Source Evidence Paths

- `packages/core/system-prompt/src/index.ts`
- `packages/subagent/tool-subagent/src/index.ts`
- `packages/skill/tool-skill/src/index.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness DeepSeek/deepseek-harness
```

<!-- prompt-archive-assembly-v1:{"harness":"deepseek-harness","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"plugin-registry-tools","loading":"dynamic scoped plugin registration (`defineTool`)","source_dir":"tools"}]} -->
