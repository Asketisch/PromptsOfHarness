---
harness: codex
vendor: OpenAI
kind: official
source_repo: "https://github.com/openai/codex"
commit: 55c37f6b8034b27e48bf689a38292b80aa504e5c
message_role: developer
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `OpenAI / codex` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/openai/codex` (`55c37f6b8034`)
- **Primary Instruction Role**: `developer`
- **Prefix / Cache Boundary**: Base `developer` instructions + tool schemas form cached prefix; turn-level environment/permissions appended separately.

## 1. Injection Order Overview

```mermaid
flowchart TD
    S0["1. system_prompt [developer]"]
    S1["2. subagents [system-or-task-tool]"]
    S0 --> S1
    S2["3. mcp_instructions [system-section-or-tool]"]
    S1 --> S2
    S3["4. skills_catalog [system-or-reminder]"]
    S2 --> S3
    S4["5. tools [responses-api-tools]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `developer` | eager (session start / prefix cached) | `system-prompts/` (32) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (8) | Built-in roles (`explorer`, `worker`, archived `awaiter`) advertised via spawn tool |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | MCP tools merged into Responses API tool list + resource read tools |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (52) | Skill catalog rendered via `catalog_prompt.rs` |
| 5 | `tools` | `responses-api-tools` | eager (cached prefix) + ToolSearch deferred | `tools/` (22) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Responses API `tools` JSON array (`ResponsesApiTool` / `ToolSpec::Function`), strict/defer flags controlled by `spec_plan.rs`.
- **MCP Loading & Server Instructions**: MCP server tools + `list_mcp_resources` / `list_mcp_resource_templates` / `read_mcp_resource`; `apps` connector gateway via `ToolSearch`.
- **Skills Trigger & Script Layout**: `codex-rs/ext/skills` discovers repo/user/bundled skills; injects compact catalog (`catalog_prompt.rs`) and loads `SKILL.md` on explicit/implicit trigger.
- **Subagents Dispatch & Config**: Built-in roles (`default`, `explorer`, `worker`, archived `awaiter`) defined in `agent/role.rs` + `assets/agent/builtins/*.toml`; spawned via `spawn_agent`.

## 3. Source Evidence Paths

- `codex-rs/core/src/session/mod.rs`
- `codex-rs/core/src/tools/spec_plan.rs`
- `codex-rs/ext/skills/src/catalog_prompt.rs`
- `codex-rs/core/src/agent/role.rs`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness OpenAI/codex
```

<!-- prompt-archive-assembly-v1:{"harness":"codex","message_role":"developer","slots":[{"slot":"system_prompt","channel":"developer","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"responses-api-tools","loading":"eager (cached prefix) + ToolSearch deferred","source_dir":"tools"}]} -->
