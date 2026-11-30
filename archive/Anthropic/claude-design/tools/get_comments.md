---
tool: get_comments
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `get_comments`

## 1. Description（模型可见描述）

Read unresolved comments left on this project by collaborators. Only call this when the user explicitly asks about comments or asks you to address them. Returns one text block; if truncated, call again with the offset shown at the end.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `offset` | `number` | No | `-` | Character offset into the comment dump for paging. Omit or 0 for the start. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "get_comments",
  "parameters": {
    "properties": {
      "offset": {
        "description": "Character offset into the comment dump for paging. Omit or 0 for the start.",
        "type": "number"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
