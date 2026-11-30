---
tool: fig_read
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_read`

## 1. Description（模型可见描述）

Read a file from the mounted .fig virtual filesystem.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `number` | No | `-` | Max lines to return (default 1000). |
| `offset` | `number` | No | `-` | Line offset (0-indexed, default 0). |
| `path` | `string` | Yes | `-` | File path, e.g. "/home/hero/index.jsx". |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_read",
  "parameters": {
    "properties": {
      "limit": {
        "description": "Max lines to return (default 1000).",
        "type": "number"
      },
      "offset": {
        "description": "Line offset (0-indexed, default 0).",
        "type": "number"
      },
      "path": {
        "description": "File path, e.g. "/home/hero/index.jsx".",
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
