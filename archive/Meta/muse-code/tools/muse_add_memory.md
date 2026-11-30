---
tool: muse_add_memory
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_add_memory`

## 1. Description（模型可见描述）

Add Markdown content to local memory: creates the file when it is missing, appends to the end when it already exists, and does not overwrite existing content. Use muse.edit_memory for exact replacements.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `content` | `string` | Yes | `-` | Markdown content to append. Existing file content is preserved. |
| `description` | `string` | No | `-` | Optional short summary for future recall. |
| `path` | `string` | Yes | `-` | Relative Markdown path under the selected memory scope root. |
| `scope` | `string (`personal`, `personal_project`, `project`)` | No | `-` | Memory scope. Defaults to personal_project. |
| `type` | `string (`user`, `feedback`, `project`, `reference`)` | No | `-` | Optional memory note type for future recall. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.add_memory",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "content": {
        "description": "Markdown content to append. Existing file content is preserved.",
        "type": "string"
      },
      "description": {
        "description": "Optional short summary for future recall.",
        "type": "string"
      },
      "path": {
        "description": "Relative Markdown path under the selected memory scope root.",
        "type": "string"
      },
      "scope": {
        "description": "Memory scope. Defaults to personal_project.",
        "enum": [
          "personal",
          "personal_project",
          "project"
        ],
        "type": "string"
      },
      "type": {
        "description": "Optional memory note type for future recall.",
        "enum": [
          "user",
          "feedback",
          "project",
          "reference"
        ],
        "type": "string"
      }
    },
    "required": [
      "path",
      "content"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
