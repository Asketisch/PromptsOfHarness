---
harness: qwen-code
vendor: Qwen
kind: official
source_repo: "https://github.com/QwenLM/qwen-code"
commit: 3e0cbaa63144e57441103db536cc10b1637a3d0e
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Qwen / qwen-code` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/QwenLM/qwen-code` (`3e0cbaa63144`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `prompt-context-order.ts` + `assembleSystemPrompt` joins `base` + `mediaGuidance` + `contextFiles` + `appendPrompt` + `autoMemory`.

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
    S4["5. tools [api-tools-or-model-call-format]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `system` | eager (session start / prefix cached) | `system-prompts/` (6) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (12) | `AgentTool` injects `BuiltinAgentRegistry` descriptions; `Explore`/`review-agent` use closed allowlists |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (0) | Dynamic MCP tools + `read_mcp_resource` |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (24) | Bundled skills catalog injected on startup (when `Skill` tool is enabled) |
| 5 | `tools` | `api-tools-or-model-call-format` | eager + deferred (`tool_search` + `tool_call`) | `tools/` (52) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: `BaseDeclarativeTool` parameter JSON schemas; supports native FC, XML (`qwen3-coder`), JSON (`qwen-vl`), or Gemma 4 formats.
- **MCP Loading & Server Instructions**: `mcp-tool.ts` + `read-mcp-resource.ts` + deferred `tool_search` / `tool_call` bridge for large MCP/computer-use surfaces.
- **Skills Trigger & Script Layout**: `skill-manager.ts` discovers bundled/project skills; `skill` tool loads instructions while `review-agent` intentionally omits `skill` to save catalogue tokens.
- **Subagents Dispatch & Config**: `BuiltinAgentRegistry` (`general-purpose`, `Explore`, `statusline-setup`, `review-agent`, `claude-code`, `codex`).

## 3. Source Evidence Paths

- `packages/core/src/core/prompt-context-order.ts`
- `packages/core/src/core/client.ts`
- `packages/core/src/subagents/builtin-agents.ts`
- `packages/core/src/skills/skill-manager.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Qwen/qwen-code
```

<!-- prompt-archive-assembly-v1:{"harness":"qwen-code","message_role":"system","slots":[{"slot":"system_prompt","channel":"system","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"api-tools-or-model-call-format","loading":"eager + deferred (`tool_search` + `tool_call`)","source_dir":"tools"}]} -->
