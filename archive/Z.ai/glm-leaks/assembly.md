---
harness: glm-leaks
vendor: Z.ai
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

# `Z.ai / glm-leaks` Prompt & Tool Assembly Protocol

- **Source Kind**: `third-party` · `https://github.com/asgeirtj/system_prompts_leaks` (`4426e53a8746`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Third-party snapshot: `# System prompt` followed by `# Tools`, `# Skills`, `# Agents` blocks.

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
    S4["5. tools [inline-# Tools-JSONSchema]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (1) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (6) | `GLM/agents/*.md` + `# Agents` catalog |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | MCP tools via `mcp__*` |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (86) | `# Skills` section + `GLM/skills/*/SKILL.md` |
| 5 | `tools` | `inline-# Tools-JSONSchema` | eager core tools + ToolSearch | `tools/` (35) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: JSONSchema blocks inside `# Tools` (`<!-- slot: tools -->`).
- **MCP Loading & Server Instructions**: MCP/tool search deferred loading when configured.
- **Skills Trigger & Script Layout**: `# Skills` catalog block in snapshot (`<!-- slot: skills_catalog -->`) + `skills/*/SKILL.md`.
- **Subagents Dispatch & Config**: `# Agents` block (`<!-- slot: subagents -->`) + `GLM/agents/*.md` (`Explore`, `general-purpose`, `visual-judge`).

## 3. Source Evidence Paths

- `GLM/zcode-desktop.md`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Z.ai/glm-leaks
```

<!-- prompt-archive-assembly-v1:{"harness":"glm-leaks","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"inline-# Tools-JSONSchema","loading":"eager core tools + ToolSearch","source_dir":"tools"}]} -->
