---
tool: toolsearch
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-toolsearch-input-validation-note.md
evidence_paths:
  - system-prompts/tool-description-toolsearch-input-validation-note.md
  - system-prompts/tool-description-toolsearch-opening-system-message-wording.md
  - system-prompts/tool-description-toolsearch-opening.md
  - system-prompts/tool-description-toolsearch-second-part.md
  - system-prompts/tool-description-toolsearch-unfetched-tool-note.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `toolsearch`

## 1. Description（模型可见描述）

### toolsearch-input-validation-note

<!--
name: "Tool Description: ToolSearch (input validation note)"
description: "Explains the InputValidationError failure for unfetched deferred tools and requires selecting named deferred tools before calling them"
ccVersion: "2.1.231"
-->
 Until fetched, only the name is known — there is no parameter schema, so calling the tool fails with InputValidationError. When any instruction, system reminder, or other tool's description names a deferred tool, fetch it with query "select:<name>" before calling it.

### toolsearch-opening-system-message-wording

<!--
name: "Tool Description: ToolSearch (opening, system message wording)"
description: "Introduces ToolSearch as the schema loader for deferred tools that appear by name in a message from the system"
ccVersion: "2.1.323"
-->
Fetches full schema definitions for deferred tools so they can be called.

Deferred tools appear by name in a message from the system.

### toolsearch-opening

<!--
name: "Tool Description: ToolSearch (opening)"
description: "Introduces ToolSearch as the schema loader for deferred tools announced by name in system reminders"
ccVersion: "2.1.231"
-->
Fetches full schema definitions for deferred tools so they can be called.

Deferred tools appear by name in <system-reminder> messages.

### toolsearch-second-part

<!--
name: "Tool Description: ToolSearch (second part)"
description: "Explains how queries match deferred tools and load their complete JSON Schema definitions for subsequent calls"
ccVersion: "2.1.178"
-->
 This tool takes a query, matches it against the deferred tool list, and returns the matched tools' complete JSONSchema definitions inside a <functions> block. Once a tool's schema appears in that result, it is callable exactly like any tool defined at the top of the prompt.

Result format: each matched tool appears as one <function>{"description": "...", "name": "...", "parameters": {...}}</function> line inside the <functions> block — the same encoding as the tool list at the top of this prompt.

Query forms:
- "select:Read,Edit,Grep" — fetch these exact tools by name
- "notebook jupyter" — keyword search, up to max_results best matches
- "+slack send" — require "slack" in the name, rank by remaining terms

### toolsearch-unfetched-tool-note

<!--
name: "Tool Description: ToolSearch (unfetched tool note)"
description: "Explains that deferred tools expose no callable parameter schema until ToolSearch fetches them"
ccVersion: "2.1.231"
-->
 Until fetched, only the name is known — there is no parameter schema, so the tool cannot be invoked.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
