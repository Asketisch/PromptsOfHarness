---
tool: searchskills
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-searchskills.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `searchskills`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: SearchSkills"
description: "Describes the SearchSkills tool for finding relevant claude.ai skills by keyword and suggesting add cards when results fit"
ccVersion: "2.1.221"
-->
Search the user's claude.ai skills by keyword. Call this when a skill (a reference document or instruction set the user has uploaded or enabled) might help complete the task.

Examples:
- "follow the team's PR guidelines" → keywords ["pr", "review", "guidelines"]
- "export this as a slide deck" → keywords ["pptx", "slides", "presentation"]

Returns a ranked list with id, name, description, and whether the skill is enabled. When results fit and SuggestSkills is among your tools, call it to render the add card; otherwise relay the relevant results in text instead. If nothing relevant, proceed without mentioning that you searched.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
