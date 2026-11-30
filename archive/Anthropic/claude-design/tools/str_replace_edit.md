---
tool: str_replace_edit
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `str_replace_edit`

## 1. Description（模型可见描述）

Apply one or more exact-string replacements to a file, atomically. When you have multiple edits to the same file, pass them together in a single call via `edits: [{old_string, new_string}, ...]` — do NOT make separate str_replace_edit calls for each one. Each old_string must appear exactly once in the file. ALWAYS prefer this over write_file unless you are drastically rewriting the content. You MUST read the file first before editing.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `edits` | `string` | No | `-` | Multiple replacements to apply atomically in one call, e.g. [{"old_string":"<h1>Old","new_string":"<h1>New"},{"old_string":"color: red","new_string":"color: blue"}]. PREFERRED when you have more than one edit to this file — all-or-nothing, so a no-match on one leaves the file unchanged. Write each old_string as it appears in the file as-read; edits are applied in order and must not overlap (an earlier new_string must not create or remove a later old_string match). |
| `new_string` | `string` | Yes | `-` | Replacement text (used with old_string) |
| `old_string` | `string` | Yes | `-` | Exact text to find (must be unique in file). For a single replacement only — when you have more than one, use the `edits` array instead. |
| `path` | `string` | No | `-` | File path relative to project root |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "str_replace_edit",
  "parameters": {
    "properties": {
      "edits": {
        "description": "Multiple replacements to apply atomically in one call, e.g. [{"old_string":"<h1>Old","new_string":"<h1>New"},{"old_string":"color: red","new_string":"color: blue"}]. PREFERRED when you have more than one edit to this file — all-or-nothing, so a no-match on one leaves the file unchanged. Write each old_string as it appears in the file as-read; edits are applied in order and must not overlap (an earlier new_string must not create or remove a later old_string match).",
        "items": {
          "properties": {
            "new_string": {
              "description": "Replacement text",
              "type": "string"
            },
            "old_string": {
              "description": "Exact text to find (must be unique in file)",
              "type": "string"
            }
          },
          "required": [
            "old_string",
            "new_string"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "new_string": {
        "description": "Replacement text (used with old_string)",
        "type": "string"
      },
      "old_string": {
        "description": "Exact text to find (must be unique in file). For a single replacement only — when you have more than one, use the `edits` array instead.",
        "type": "string"
      },
      "path": {
        "description": "File path relative to project root",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
