---
harness: minimax-code
vendor: MiniMax
kind: official
source_repo: "https://github.com/MiniMax-AI/minimax-code"
commit: 8928e540d8533886f13cb78687616591cc50fe4c
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `MiniMax / minimax-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/MiniMax-AI/minimax-code` (`8928e540d853`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `local-agent-config-builder.ts` builds `SystemPromptFacts`; `compose-system-prompt.ts` orders identity (`_v2/*/SYSTEM.md.hbs` with runtime rules inserted), instructions, environment, memory blocks, and `catalog`.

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
    S4["5. tools [api-tools + optional PTC inline block]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (65) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (10) | `builtin-agents.json` loads per-agent `agent.md` tool filter & prompt |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | `builtin-matrix` eager vs `configured` deferred (`runtime-tools.ts`) |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (572) | Skill catalog composed as a late layer (`facts.skillsCatalog`) |
| 5 | `tools` | `api-tools + optional PTC inline block` | eager builtin tools + deferred configured MCP (`mcp_invoke`) | `tools/` (10) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: TypeBox / pi-mono tools + Programmatic Tool Calling (`PTC_TOOL_CALLS.md.hbs`) conditionally injected at `@root.ptc.section`.
- **MCP Loading & Server Instructions**: `runtime-tools.ts` classifies MCP tools as `builtin-matrix` (eager) vs `configured` (eligible for defer via `mcp_invoke`).
- **Skills Trigger & Script Layout**: Built-in `mavis/skills` & `local-runtime/assets/skills` indexed into `facts.skillsCatalog` and read via `read` / skill helpers.
- **Subagents Dispatch & Config**: `builtin-agents.json` registers `mavis`, `explore`, `worker`, `verifier`; each subagent owns `agent.md` allowlist + `system-prompt.md.hbs`.

## 3. Source Evidence Paths

- `packages/local-runtime-v2/src/service/turn-system/agent-host/preparation/local-agent-config-builder.ts`
- `packages/harness/src/agent-host/preparation/system-prompt/compose-system-prompt.ts`
- `packages/local-runtime-v2/assets/agents/builtin-agents.json`
- `packages/local-runtime-v2/src/service/mcp/tools/runtime-tools.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness MiniMax/minimax-code
```

<!-- prompt-archive-assembly-v1:{"harness":"minimax-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"api-tools + optional PTC inline block","loading":"eager builtin tools + deferred configured MCP (`mcp_invoke`)","source_dir":"tools"}]} -->
