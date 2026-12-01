---
harness: claude-code
vendor: Anthropic
kind: third-party
source_repo: "https://github.com/asgeirtj/system_prompts_leaks"
commit: 6a053c2e4706d9df92b08a090fd8150ba87c56ae
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Anthropic / claude-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `third-party` · `https://github.com/asgeirtj/system_prompts_leaks` (`6a053c2e4706`)
- **Merged Additional Sources**: `https://github.com/anthropics/claude-code` (`npm-2.1.333-56ba104d6b29`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Third-party snapshot: single long `system` prompt embeds `## Agents`, `## MCP Server Instructions`, `## Skills`, auto-mode note, date, then `# Tools` XML/JSONSchema definitions.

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
    S4["5. tools [inline-# Tools-JSONSchema / API tools]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (827) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (20) | `## Agents` summary list in system prompt; `agents/*.md` defines prompt & tool policy |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (42) | Per-server instructions in `## MCP Server Instructions` + `mcp__*` tool schemas |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (477) | `## Skills` trigger list in system prompt; `Skill` tool loads `SKILL.md` |
| 5 | `tools` | `inline-# Tools-JSONSchema / API tools` | eager core tools + deferred MCP via `ToolSearch` | `tools/` (68) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Snapshot captures Anthropic `<antml:function_calls>` + JSONSchema blocks inside `# Tools` (`<!-- slot: tools -->`), paired with `ToolSearch` deferred loading.
- **MCP Loading & Server Instructions**: `## MCP Server Instructions` (`<!-- slot: mcp_instructions -->`) + `mcp__<server>__<tool>` schemas inside `# Tools` (many deferred via `ToolSearch`).
- **Skills Trigger & Script Layout**: `## Skills` (`<!-- slot: skills_catalog -->`) lists `skill_name: trigger description`; `Skill` tool loads full `SKILL.md`.
- **Subagents Dispatch & Config**: `## Agents` (`<!-- slot: subagents -->`) advertises `agents/*.md` summaries + tool allow/disallow lists; `Agent` tool spawns isolated child loop.

## 3. Source Evidence Paths

- `Anthropic/claude-code/claude-code-opus-5.5.md`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Anthropic/claude-code
```

<!-- prompt-archive-assembly-v1:{"harness":"claude-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"inline-# Tools-JSONSchema / API tools","loading":"eager core tools + deferred MCP via `ToolSearch`","source_dir":"tools"}]} -->
