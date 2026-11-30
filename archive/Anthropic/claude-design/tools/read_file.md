---
tool: read_file
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `read_file`

## 1. Description（模型可见描述）

Read the contents of a file. Returns up to 2000 lines by default; use offset/limit to paginate.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `number` | No | `-` | Max lines to return. Default: 2000 |
| `offset` | `number` | No | `-` | Line offset to start reading from (0-indexed). Default: 0 |
| `path` | `string` | Yes | `-` | File path relative to project root, OR /projects/<projectId>/<path> to read from another project (read-only, requires view access) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "read_file",
  "parameters": {
    "properties": {
      "limit": {
        "description": "Max lines to return. Default: 2000",
        "type": "number"
      },
      "offset": {
        "description": "Line offset to start reading from (0-indexed). Default: 0",
        "type": "number"
      },
      "path": {
        "description": "File path relative to project root, OR /projects/<projectId>/<path> to read from another project (read-only, requires view access)",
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
