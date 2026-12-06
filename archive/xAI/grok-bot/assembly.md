---
harness: grok-bot
vendor: xAI
kind: third-party
source_repo: "https://github.com/asgeirtj/system_prompts_leaks"
commit: 4426e53a87465a4e96212f7c7d24b8825eac77c3
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `xAI / grok-bot` Prompt & Tool Assembly Protocol

- **Source Kind**: `third-party` · `https://github.com/asgeirtj/system_prompts_leaks` (`4426e53a8746`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Third-party snapshot: `# 1. System Prompt` -> `# 2. Subagent and Variant Prompts` -> `# 3. Runtime-Injected Context` -> `# 4. Tools`.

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
    S4["5. tools [inline-# 4. Tools]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (4) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (2) | Section `# 2. Subagent and Variant Prompts` |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | Managed dynamically via `AddMcpServer` / `AuthenticateMcpServer` |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (54) | `xAI/grok-bot/skills/*.md` |
| 5 | `tools` | `inline-# 4. Tools` | eager core + dynamic MCP/connector tools | `tools/` (43) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Tool sections `## 4.N <Name>` inside `# 4. Tools` (`<!-- slot: tools -->`).
- **MCP Loading & Server Instructions**: `AddMcpServer` / `AuthenticateMcpServer` manage MCP connections dynamically.
- **Skills Trigger & Script Layout**: `UpdateSkill` + `xAI/grok-bot/skills/*.md`.
- **Subagents Dispatch & Config**: `# 2. Subagent and Variant Prompts` (`<!-- slot: subagents -->`) + `SendToAgent` / `CreateAgent`.

## 3. Source Evidence Paths

- `xAI/grok-bot/grok-bot.md`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness xAI/grok-bot
```

<!-- prompt-archive-assembly-v1:{"harness":"grok-bot","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"inline-# 4. Tools","loading":"eager core + dynamic MCP/connector tools","source_dir":"tools"}]} -->
