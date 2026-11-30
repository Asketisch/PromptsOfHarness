---
tool: write
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-write-read-existing-file-first.md
evidence_paths:
  - system-prompts/tool-description-write-read-existing-file-first.md
  - system-prompts/tool-description-write.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `write`

## 1. Description（模型可见描述）

### write-read-existing-file-first

<!--
name: "Tool Description: Write (read existing file first)"
description: "Tool description for Write in environments where existing files must be read before overwrite"
ccVersion: "2.1.285"
variables:
  - "READ_TOOL_NAME"
  - "EDIT_TOOL_NAME"
-->
Writes a file to the local filesystem, overwriting if one exists.

When to use: creating a new file, or fully replacing one you've already ${READ_TOOL_NAME}. Overwriting an existing file you haven't ${READ_TOOL_NAME} will fail. For partial changes, use ${EDIT_TOOL_NAME} instead.

### write

<!--
name: "Tool Description: Write"
description: "Tool for writing files to the local filesystem"
ccVersion: "2.1.285"
variables:
  - "READ_BEFORE_WRITE_NOTE_FN"
-->
Writes a file to the local filesystem.

Usage:
- This tool will overwrite the existing file if there is one at the provided path.${READ_BEFORE_WRITE_NOTE_FN()}
- Prefer the Edit tool for modifying existing files — it only sends the diff. Only use this tool to create new files or for complete rewrites.
- NEVER create documentation files (*.md) or README files unless explicitly requested by the User.
- Only use emojis if the user explicitly requests it. Avoid writing emojis to files unless asked.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
