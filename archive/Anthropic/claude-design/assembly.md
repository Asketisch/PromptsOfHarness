---
harness: claude-design
vendor: Anthropic
kind: third-party
source_repo: "https://github.com/asgeirtj/system_prompts_leaks"
commit: dc6d947062e54edc7f6859d51c61183ba31a0f85
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Anthropic / claude-design` Prompt & Tool Assembly Protocol

- **Source Kind**: `third-party` · `https://github.com/asgeirtj/system_prompts_leaks` (`dc6d947062e5`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Third-party snapshot archive; see `system-prompts/` and upstream repository sources.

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
    S4["5. tools [tools]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (1) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (0) | per-harness built-in subagents |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | dynamic if configured |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (21) | bundled skills catalog + lazy load |
| 5 | `tools` | `tools` | per-harness | `tools/` (62) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Individual normalized tool Markdown files under `tools/`.
- **MCP Loading & Server Instructions**: See `mcp/` if captured in upstream sources.
- **Skills Trigger & Script Layout**: See `skills/` for bundled skill definitions and companion scripts.
- **Subagents Dispatch & Config**: See `subagents/<agent>/` for paired `prompt.md` and `tool-config.md`.

## 3. Source Evidence Paths

- `Anthropic/claude-design/claude-design.md`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Anthropic/claude-design
```

<!-- prompt-archive-assembly-v1:{"harness":"claude-design","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"tools","loading":"per-harness","source_dir":"tools"}]} -->
