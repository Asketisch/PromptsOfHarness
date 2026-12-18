---
harness: mistral-vibe
vendor: Mistral
kind: official
source_repo: "https://github.com/mistralai/mistral-vibe"
commit: c4b1c91aad74874eee7e2d8f19b75ad73b7d9f60
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Mistral / mistral-vibe` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/mistralai/mistral-vibe` (`c4b1c91aad74`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `vibe/app_server/_runtime.py` builds one `system` message: product prompt variant -> client-surface block -> Rust core guidance/sections -> project context -> AGENTS.md docs; tool schemas travel beside it.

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
    S4["5. tools [pydantic-json-schema tool schemas]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (34) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (4) | Built-in `explore` subagent advertised through the `task` tool and the agent catalog |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | MCP proxy tools `<alias>_<tool>`; per-server `prompt` field appended as a hint, no MCP prompt section |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (15) | Rust core renders `## Available Skills` + `## Skill catalog`; `skill` tool loads `SKILL.md` |
| 5 | `tools` | `pydantic-json-schema tool schemas` | eager per session (tool set resolved at startup) | `tools/` (25) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Pydantic argument models rendered as JSON Schema by `BaseTool.get_parameters()`; model-visible description comes from the sibling `prompts/<tool>.md` file, falling back to the class-level `description`.
- **MCP Loading & Server Instructions**: MCP servers are configured in the host config (`MCPServer` = stdio/http/streamable-http + `MCPOAuth`); `MCPRegistry` discovers them and builds proxy tool classes named `<alias>_<tool>`. No MCP system-prompt fragment exists.
- **Skills Trigger & Script Layout**: `SkillManager` discovers `<dir>/<name>/SKILL.md`; the Rust core renders `## Available Skills` plus a `## Skill catalog` of name/description pairs, and the `skill` tool loads the body on demand.
- **Subagents Dispatch & Config**: `BUILTIN_AGENTS` in `vibe/core/agents/models.py` defines `default` and the read-only `explore` subagent; the `task` tool spawns `explore` by default.

## 3. Source Evidence Paths

- `vibe/app_server/_runtime.py`
- `vibe/app_server/_surface_instructions.py`
- `vibe/core/prompts/__init__.py`
- `vibe/core/tools/base.py`
- `vibe/core/tools/mcp/registry.py`
- `vibe/core/skills/manager.py`
- `vibe/core/agents/models.py`
- `harness/core/src/core/prompt/default_prompts.json`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Mistral/mistral-vibe
```

<!-- prompt-archive-assembly-v1:{"harness":"mistral-vibe","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"pydantic-json-schema tool schemas","loading":"eager per session (tool set resolved at startup)","source_dir":"tools"}]} -->
