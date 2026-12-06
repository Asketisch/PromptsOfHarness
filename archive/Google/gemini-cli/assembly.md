---
harness: gemini-cli
vendor: Google
kind: official
source_repo: "https://github.com/google-gemini/gemini-cli"
commit: 8ba1fdb293b6647f5f66a0a2fe91cb590d16b6f6
message_role: system
injection_order:
  - system_prompt
  - subagents
  - mcp_instructions
  - skills_catalog
  - tools
---

# `Google / gemini-cli` Prompt & Tool Assembly Protocol

- **Source Kind**: `official` · `https://github.com/google-gemini/gemini-cli` (`8ba1fdb293b6`)
- **Primary Instruction Role**: `system`
- **Prefix / Cache Boundary**: `client.ts` builds core system instruction via `getCoreSystemPrompt`, appended by dynamic user memory / IDE context.

## 1. Injection Order Overview

```mermaid
flowchart TD
    S0["1. system_prompt [systemInstruction]"]
    S1["2. subagents [system-or-task-tool]"]
    S0 --> S1
    S2["3. mcp_instructions [system-section-or-tool]"]
    S1 --> S2
    S3["4. skills_catalog [system-or-reminder]"]
    S2 --> S3
    S4["5. tools [genai-function-declarations]"]
    S3 --> S4
```

| Order | Slot | Delivery Channel | Loading Strategy | Directory | Notes |
| ---: | --- | --- | --- | --- | --- |
| 1 | `system_prompt` | `systemInstruction` | eager (session start / prefix cached) | `system-prompts/` (3) | Core instructions & persona/environment layers |
| 2 | `subagents` | `system-or-task-tool` | metadata eager; child prompt lazy on spawn | `subagents/` (10) | Subagent registry (`codebase_investigator`, `generalist`, etc.) exposed to delegate tool |
| 3 | `mcp_instructions` | `system-section-or-tool` | dynamic per connected MCP server | `mcp/` (1) | Discovered MCP tools + server prompts (`mcp-prompts.ts`) |
| 4 | `skills_catalog` | `system-or-reminder` | name+description catalog eager; SKILL.md lazy on trigger | `skills/` (5) | `<available_skills>` summary in system/context; `activate_skill` loads full `SKILL.md` |
| 5 | `tools` | `genai-function-declarations` | eager per model family + deferred | `tools/` (23) | Function definitions & parameter schemas |

## 2. Mechanism Breakdown

- **Tools Injection**: `@google/genai` `FunctionDeclaration` (`parametersJsonSchema`) selected per model family (`gemini-3` vs `default-legacy`).
- **MCP Loading & Server Instructions**: Discovered MCP tools (`mcp-tool.ts`) + `getMCPServerPrompts` (`prompts/mcp-prompts.ts`) + `list_mcp_resources` / `read_mcp_resource`.
- **Skills Trigger & Script Layout**: `skillLoader.ts` / `skillManager.ts` registers `<available_skills>` metadata; `activate_skill` tool returns `<activated_skill>` instructions.
- **Subagents Dispatch & Config**: `LocalAgentDefinition` (`codebase_investigator`, `generalist`, `cli_help`, `browser_agent`) invoked via `delegate_to_agent` with Zod `outputConfig`.

## 3. Source Evidence Paths

- `packages/core/src/core/prompts.ts`
- `packages/core/src/tools/definitions/coreTools.ts`
- `packages/core/src/prompts/mcp-prompts.ts`
- `packages/core/src/skills/skillManager.ts`

## 4. Local Preview Command

```sh
python3 -m prompt_archive assemble --archive archive --harness Google/gemini-cli
```

<!-- prompt-archive-assembly-v1:{"harness":"gemini-cli","message_role":"system","slots":[{"slot":"system_prompt","channel":"systemInstruction","loading":"eager (session start / prefix cached)","source_dir":"system-prompts"},{"slot":"subagents","channel":"system-or-task-tool","loading":"metadata eager; child prompt lazy on spawn","source_dir":"subagents"},{"slot":"mcp_instructions","channel":"system-section-or-tool","loading":"dynamic per connected MCP server","source_dir":"mcp"},{"slot":"skills_catalog","channel":"system-or-reminder","loading":"name+description catalog eager; SKILL.md lazy on trigger","source_dir":"skills"},{"slot":"tools","channel":"genai-function-declarations","loading":"eager per model family + deferred","source_dir":"tools"}]} -->
