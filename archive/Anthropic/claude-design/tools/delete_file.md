---
tool: delete_file
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `delete_file`

## 1. Description（模型可见描述）

Delete one or more files or folders from the project. Folders are deleted recursively.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `paths` | `array` | Yes | `-` | Paths to delete |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "delete_file",
  "parameters": {
    "properties": {
      "paths": {
        "description": "Paths to delete",
        "items": {
          "description": "File or folder path relative to project root",
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "paths"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
