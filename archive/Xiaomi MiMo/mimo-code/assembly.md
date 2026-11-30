---
harness: mimo-code
vendor: Xiaomi MiMo
kind: official
source_repo: "https://github.com/XiaomiMiMo/MiMo-Code"
commit: 6aed4550c95a25204e50ae73f1d9893312d1782a
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Xiaomi MiMo / mimo-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/XiaomiMiMo/MiMo-Code` (`6aed4550c95a`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `llm.ts` joins `[base(default|gpt), buildMemoryInstructions, env/format, instructionFiles]` after `experimental.chat.system.transform`.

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
    S4["5. tools [provider-tool-schemas + mcp-tool-search]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (4) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (16) | `agent.ts` enforces `permission` & `hardPermission` per subagent |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | Deferred/on-demand discovery via `mcp-tool-search` |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (352) | Bundled `.bundle` skills listed in catalog; `skill` tool activates on demand |
| 5 | `tools` | `provider-tool-schemas + mcp-tool-search` | eager core tools + deferred MCP via `mcp_tool_search` | `tools/` (21) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: Vercel AI SDK / provider schemas built from Zod `parameters` + imported `.txt`/`.gpt.txt`; deferred discovery via `skill_search` / `mcp_tool_search`.
- **MCP Loading & Server Instructions**: `mcp-tool-search.ts` (`MCP_TOOL_USE_DESCRIPTION`) supports deferred discovery and execution of connected MCP tools.
- **Skills Trigger & Script Layout**: `skill/builtin/.bundle` + repository skills indexed into dynamic catalog (`skill-catalog`); `skill` tool loads body & companion scripts.
- **Subagents Dispatch & Config**: `agent/agent.ts` registry defines primary (`build`, `max`, `plan`) and subagents (`general`, `explore`, `title`, `summary`, `compaction`, `checkpoint-writer`).

## 3. Source Evidence Paths

- `packages/cli/src/session/llm.ts`
- `packages/cli/src/session/system.ts`
- `packages/cli/src/agent/agent.ts`
- `packages/cli/src/tool/mcp-tool-search.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Xiaomi MiMo/mimo-code
```

<!-- prompt-archive-assembly-v1:{"harness":"mimo-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"provider-tool-schemas + mcp-tool-search","loading":"eager core tools + deferred MCP via `mcp_tool_search`","source_dir":"tools"}]} -->
