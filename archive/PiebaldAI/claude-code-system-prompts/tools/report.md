---
tool: report
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-report-code-review-findings.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `report`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Report code-review findings"
description: "Tool description for reporting verified code-review findings as a typed list for host UI rendering"
ccVersion: "2.1.196"
-->
Report code-review findings as a typed list so the host UI can render them. Use this only when the active code-review instructions tell you to report findings with this tool; otherwise follow whatever output format those instructions specify. When reporting a review's results, call it once with the verified findings ranked most-severe first (empty array if nothing survived verification) and do not also print the findings as text. When re-reporting after applying fixes (only if the apply instructions ask for it), set `outcome` on each finding to what actually happened.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
