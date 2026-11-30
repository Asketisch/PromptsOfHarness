---
harness: zcode
vendor: Z.ai
kind: official
source_repo: "https://github.com/zai-org/ZCode"
commit: a4b4445141eb7d3b3e99eada9292775383bfc44e
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Z.ai / zcode` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/zai-org/ZCode` (`a4b4445141eb`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: 3 `system` messages built by `ContextBuilder` (`cli-prefix`, cache-stable `identity+security+harness`, dynamic/reminders).

## 1. Injection Order Overview

```mermaid
flowchart TD
    S0["1. system_prompt [system[0..2]]"]
    S1["2. subagents [system-or-task-tool]"]
    S0 --> S1
    S2["3. mcp_instructions [system-section-or-tool]"]
    S1 --> S2
    S3["4. skills_catalog [system-or-reminder]"]
    S2 --> S3
    S4["5. tools [api-tools-array + DeferredToolCall]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system[0..2]` | eager (session start / prefix cached) | `system-prompts/` (3) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (4) | `formatAgentProfilesForPrompt` injected into `Agent` tool description |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | MCP servers normalized per workspace/subagent policy |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (55) | Incremental skill listing reminder; `Skill` tool reads `SKILL.md` |
| 5 | `tools` | `api-tools-array + DeferredToolCall` | eager core tools + deferred via ToolSearch | `tools/` (13) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: JSON Schema array built via `@zcode/contracts` (`toToolJsonSchema`) + `ToolSearch` / `DeferredToolCall` lazy loading.
- **MCP Loading & Server Instructions**: Per-agent scoped MCP server config (`subagent/mcp-config.ts`), `wait-for-mcp-servers`, and dynamic MCP tool naming.
- **Skills Trigger & Script Layout**: `skills/listing.ts` builds session skill catalog injected incrementally via `context/sections/skills.ts` reminder; `Skill` tool loads full body.
- **Subagents Dispatch & Config**: `subagent/profile.ts` normalizes `general-purpose` (`*`) and `Explore` (direct vs embeddedSearch tool allowlist); `formatAgentProfilesForPrompt` advertises types.

## 3. Source Evidence Paths

- `apps/zcode-cli/packages/core/src/context/builder.ts`
- `apps/zcode-cli/packages/core/src/subagent/profile.ts`
- `apps/zcode-cli/packages/core/src/subagent/mcp-config.ts`
- `apps/zcode-cli/packages/core/src/skills/listing.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Z.ai/zcode
```

<!-- prompt-archive-assembly-v1:{"harness":"zcode","message_role":"system","slots":[{"slot":"system_prompt","channel":"system[0..2]","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"api-tools-array + DeferredToolCall","loading":"eager core tools + deferred via ToolSearch","source_dir":"tools"}]} -->
