---
tool: fig_grep
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_grep`

## 1. Description（模型可见描述）

Regex search across .jsx/.svg/.md files in the mounted .fig virtual filesystem (case-insensitive).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `offset` | `number` | No | `-` | Pagination offset. |
| `path` | `string` | No | `-` | Directory prefix to scope the search (default "/"). |
| `pattern` | `string` | Yes | `-` | Regex pattern to search for. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_grep",
  "parameters": {
    "properties": {
      "offset": {
        "description": "Pagination offset.",
        "type": "number"
      },
      "path": {
        "description": "Directory prefix to scope the search (default "/").",
        "type": "string"
      },
      "pattern": {
        "description": "Regex pattern to search for.",
        "type": "string"
      }
    },
    "required": [
      "pattern"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
