---
tool: local_read
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `local_read`

## 1. Description（模型可见描述）

Read the contents of a file from the user's local mounted folder. This reads from the external directory — NOT the project.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `number` | No | `-` | Max lines to return (default 1000) |
| `offset` | `number` | No | `-` | Line offset (0-indexed, default 0) |
| `path` | `string` | Yes | `-` | File path. First segment is the mounted folder name (e.g. "my-repo/src/index.ts"). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "local_read",
  "parameters": {
    "properties": {
      "limit": {
        "description": "Max lines to return (default 1000)",
        "type": "number"
      },
      "offset": {
        "description": "Line offset (0-indexed, default 0)",
        "type": "number"
      },
      "path": {
        "description": "File path. First segment is the mounted folder name (e.g. "my-repo/src/index.ts").",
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
