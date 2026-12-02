---
harness: kimi-code
vendor: MoonshotAI
kind: official
source_repo: "https://github.com/MoonshotAI/kimi-code"
commit: 701c7d609785f220969d6a26e3bd2f6c011a3250
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `MoonshotAI / kimi-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/MoonshotAI/kimi-code` (`701c7d609785`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `profile-shared.ts` interpolates `${role_additional}`, `${coding_section}`, `${delivering_work_section}`, `${agents_section}`, `# Skills`.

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
    S4["5. tools [api-tools-array]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (6) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (6) | `profiles.ts` registers `coder` and read-only `explore` |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | Granted via `mcp__*` tool pattern in writable profiles |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (10) | `# Skills` section prose + `${skills}` list; `Skill` tool loads content |
| 5 | `tools` | `api-tools-array` | eager filtered per AgentProfile (`AGENT_TOOLS` / `EXPLORE_TOOLS`) | `tools/` (40) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Zod `*InputSchema` converted via `toInputJsonSchema`; optional conditional Markdown overlays (`agent-background-enabled.md`).
- **MCP Loading & Server Instructions**: `Agent`/`Coder` profiles grant `mcp__*` wildcard; `Explore` omits `mcp__*` to stay fast & read-only.
- **Skills Trigger & Script Layout**: `skillCatalog.ts` populates `${skills}` inside `# Skills` section; `Skill` tool activates bundled/project skills.
- **Subagents Dispatch & Config**: Registered via `registerAgentProfile` (`agent`, `coder`, `explore`); spawns apply `TASK_AGENT_ROLE_PREFIX` + role overlay.

## 3. Source Evidence Paths

- `packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts`
- `packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts`
- `packages/agent-core-v2/src/features/skill/prompt.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness MoonshotAI/kimi-code
```

<!-- prompt-archive-assembly-v1:{"harness":"kimi-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"api-tools-array","loading":"eager filtered per AgentProfile (`AGENT_TOOLS` / `EXPLORE_TOOLS`)","source_dir":"tools"}]} -->
