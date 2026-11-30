---
harness: grok-build
vendor: xAI
kind: official
source_repo: "https://github.com/xai-org/grok-build"
commit: 2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `xAI / grok-build` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/xai-org/grok-build` (`2bdd1d6a6369`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `context.rs` renders MiniJinja `PromptMode::Extend` (built-in base + optional body) or `Full` with `TemplateOverride` (Custom/Codex).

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
    S4["5. tools [api-tools-with-toolset-routing]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (17) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (6) | `task` tool description injects `BUILTIN_SUBAGENTS` (`tools.by_kind.*`) |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | Dynamic MCP tools bridged into session `ToolRegistry` |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (0) | `prompt/skills.rs` injects skill list into template context |
| 5 | `tools` | `api-tools-with-toolset-routing` | eager filtered by mode/audience (`tool_list.rs`) | `tools/` (27) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: `xai-grok-tools` + `tool_list.rs` selects toolset (`grok_build`, `concise`, `hashline`, `opencode`) and resolves `${{ tools.by_kind.* }}` names.
- **MCP Loading & Server Instructions**: Dynamic MCP bridge renders MCP tool namespaces alongside built-in Rust tool specs.
- **Skills Trigger & Script Layout**: `prompt/skills.rs` discovers worktree/user/plugin skills and renders skill metadata block into MiniJinja context.
- **Subagents Dispatch & Config**: `BuiltinSubagent` (`general-purpose`, `explore`, `plan`) rendered via `subagent_prompt.md` + `ToolKind` filtering.

## 3. Source Evidence Paths

- `crates/codegen/xai-grok-agent/src/prompt/context.rs`
- `crates/codegen/xai-grok-agent/src/tool_list.rs`
- `crates/codegen/xai-grok-agent/src/prompt/skills.rs`
- `crates/common/xai-tool-types/src/task.rs`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness xAI/grok-build
```

<!-- prompt-archive-assembly-v1:{"harness":"grok-build","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"api-tools-with-toolset-routing","loading":"eager filtered by mode/audience (`tool_list.rs`)","source_dir":"tools"}]} -->
