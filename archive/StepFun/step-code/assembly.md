---
harness: step-code
vendor: StepFun
kind: official
source_repo: "https://github.com/stepfun-ai/Step-Code"
commit: e40270cb4f937f70740334b6c5be1b67c7057862
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `StepFun / step-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/stepfun-ai/Step-Code` (`e40270cb4f93`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `core/system-prompt.ts` concatenates `[introduction, availableTools, guidelines, appendPrompt, project_context, skills, stepAppendix, cwd]`.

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
    S4["5. tools [typebox-tool-schemas + TOOL_RULES]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (5) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (16) | `step-subagent-agents.ts` (`general`, `explore`, `review`, `planner`) |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | `mcp-environment.ts` isolates credentials & mounts server tools |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (3) | `core/skills.ts` injects readable skills section in core prompt builder |
| 5 | `tools` | `typebox-tool-schemas + TOOL_RULES` | eager per `tool-profile.ts` | `tools/` (10) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: TypeBox `Type.Object(...)` schemas + `TOOL_RULES[<tool>]` conditional appendix injected only when that tool is active.
- **MCP Loading & Server Instructions**: `mcp-environment.ts` resolves allowlisted env vars & Step OAuth/API key fallback before mounting plugin MCP servers.
- **Skills Trigger & Script Layout**: `core/skills.ts` formats `<available_skills>` XML/Markdown entries into main prompt (`{{#if readable-skills}}`); read via `read_file`.
- **Subagents Dispatch & Config**: `step-subagent-agents.ts` registers `general`, `explore`, `review`, `planner` and advertises capabilities in `subagent` tool description.

## 3. Source Evidence Paths

- `packages/coding-agent/src/core/system-prompt.ts`
- `packages/coding-agent/src/step/system-prompt.ts`
- `packages/coding-agent/src/features/step-subagent-agents.ts`
- `packages/coding-agent/src/step/mcp-environment.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness StepFun/step-code
```

<!-- prompt-archive-assembly-v1:{"harness":"step-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"typebox-tool-schemas + TOOL_RULES","loading":"eager per `tool-profile.ts`","source_dir":"tools"}]} -->
