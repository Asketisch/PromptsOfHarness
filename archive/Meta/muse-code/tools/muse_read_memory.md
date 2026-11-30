---
tool: muse_read_memory
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_read_memory`

## 1. Description（模型可见描述）

Read a bounded line window from one local Markdown memory file. Use this when you need live memory content; reads never write to memory.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | Maximum number of lines to return. Defaults to 500. |
| `offset` | `integer` | No | `-` | 1-based line number where the read window starts. Defaults to 1. |
| `path` | `string` | Yes | `-` | Relative Markdown path under the selected memory scope root. |
| `scope` | `string (`personal`, `personal_project`, `project`)` | No | `-` | Memory scope. Defaults to personal_project. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.read_memory",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "limit": {
        "description": "Maximum number of lines to return. Defaults to 500.",
        "maximum": 2000,
        "minimum": 1,
        "type": "integer"
      },
      "offset": {
        "description": "1-based line number where the read window starts. Defaults to 1.",
        "minimum": 1,
        "type": "integer"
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
