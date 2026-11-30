---
tool: resolve_comments
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `resolve_comments`

## 1. Description（模型可见描述）

Mark one or more comments as resolved (or unresolved). Use the "id" values from get_comments.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `comment_ids` | `array` | Yes | `-` | Comment ids to update (max 100 per call) |
| `resolved` | `boolean` | Yes | `-` | true to resolve, false to reopen |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "resolve_comments",
  "parameters": {
    "properties": {
      "comment_ids": {
        "description": "Comment ids to update (max 100 per call)",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "resolved": {
        "description": "true to resolve, false to reopen",
        "type": "boolean"
      }
    },
    "required": [
      "comment_ids",
      "resolved"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
