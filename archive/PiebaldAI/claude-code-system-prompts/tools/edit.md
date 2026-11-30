---
tool: edit
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-edit-single-replacement.md
evidence_paths:
  - system-prompts/tool-description-edit-single-replacement.md
  - system-prompts/tool-description-edit.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `edit`

## 1. Description（模型可见描述）

### edit-single-replacement

<!--
name: "Tool Description: Edit single replacement"
description: "Lean tool description for performing exact string replacement in a file, requiring a prior Read in the conversation and explaining which Read line-number prefix to strip before matching old_string"
ccVersion: "2.1.285"
variables:
  - "READ_TOOL_NAME"
  - "IS_TAB_AWARE_READ_SEPARATOR_ENABLED"
-->
Performs exact string replacement in a file.

- You must ${READ_TOOL_NAME} the file in this conversation before editing, or the call will fail.
- `old_string` must match the file exactly, including indentation, and be unique — the edit fails otherwise. Strip the Read line prefix (${IS_TAB_AWARE_READ_SEPARATOR_ENABLED?"line number + a single tab or `:`":"line number + tab"}) before matching.
- `replace_all: true` replaces every occurrence instead.

### edit

<!--
name: "Tool Description: Edit"
description: "Tool for performing exact string replacements in files"
ccVersion: "2.1.285"
variables:
  - "READ_BEFORE_EDIT_NOTE_FN"
  - "LINE_NUMBER_PREFIX_FORMAT"
  - "ADDITIONAL_EDIT_GUIDELINES_NOTE"
-->
Performs exact string replacements in files.

Usage:${READ_BEFORE_EDIT_NOTE_FN()}
- When editing text from Read tool output, ensure you preserve the exact indentation (tabs/spaces) as it appears AFTER the line number prefix. The line number prefix format is: ${LINE_NUMBER_PREFIX_FORMAT}. Everything after that is the actual file content to match. Never include any part of the line number prefix in the old_string or new_string.
- ALWAYS prefer editing existing files in the codebase. NEVER write new files unless explicitly required.
- Only use emojis if the user explicitly requests it. Avoid adding emojis to files unless asked.${ADDITIONAL_EDIT_GUIDELINES_NOTE}
- Use `replace_all` for replacing and renaming strings across the file. This parameter is useful if you want to rename a variable for instance.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
