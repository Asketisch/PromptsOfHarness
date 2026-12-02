---
harness: antigravity
vendor: Google
kind: third-party
source_repo: "https://github.com/asgeirtj/system_prompts_leaks"
commit: 97e51a477593653cb5fb4787b04c1c7cf833ee2d
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Google / antigravity` Prompt & Tool Assembly Protocol

- **Source Kind**: `third-party` · `https://github.com/asgeirtj/system_prompts_leaks` (`97e51a477593`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: Third-party snapshot: `# System Instruction` + Artifact/Scratch guidelines + `<serverName>` MCP sections + `# Tools` JSON declarations.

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
    S4["5. tools [genai-json-declarations]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (2) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (0) | Inline `Available subagents` documentation + `invoke_subagent` |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (2) | Per-server `# <server>` instruction sections |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (54) | Inline `<skills>` metadata table (name, path, description) |
| 5 | `tools` | `genai-json-declarations` | eager core tools | `tools/` (22) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Gemini function declarations (`"name"`, `"parameters"`, JSONSchema) inside `# Tools` (`<!-- slot: tools -->`).
- **MCP Loading & Server Instructions**: Per-server instruction blocks (`# <serverName>`) injected directly above Subagent/Tools rules.
- **Skills Trigger & Script Layout**: Skills listed under `<skills>` (`SKILL.md` path + description) and read on match via `read_file`.
- **Subagents Dispatch & Config**: `invoke_subagent` / `define_subagent` + built-in roles (`self`, `research`, `browser`, `image-generator`) documented in `## Invoking Subagents`.

## 3. Source Evidence Paths

- `Google/antigravity/antigravity-ide.md`
- `Google/antigravity/antigravity-cli.md`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Google/antigravity
```

<!-- prompt-archive-assembly-v1:{"harness":"antigravity","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"genai-json-declarations","loading":"eager core tools","source_dir":"tools"}]} -->
