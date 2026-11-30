---
tool: subagenthandback
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-subagenthandback.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `subagenthandback`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: SubagentHandback"
description: "Describes the SubagentHandback tool a subagent calls exactly once to deliver its full final report to the agent that spawned it, noting that the call ends the run and plain-text endings are not delivered"
ccVersion: "2.1.285"
variables:
  - "SUBAGENT_HANDBACK_TOOL_NAME"
-->
Deliver your final report to the agent that spawned you (your caller). Use it once, for that hand-off only: when your work is complete, call ${SUBAGENT_HANDBACK_TOOL_NAME}({message: <your full report>}). The call ends your run, so do everything else first and put everything your caller needs in that one report. It is not a messaging channel: do not use it for progress updates or questions.

Only a report delivered through ${SUBAGENT_HANDBACK_TOOL_NAME} reaches your caller; plain text you write at the end of your run is NOT delivered. There is no recipient parameter: the report can only go to your caller.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
