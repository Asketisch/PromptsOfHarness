---
tool: show_to_user
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `show_to_user`

## 1. Description（模型可见描述）

Open a file in the USER's tab bar so they can see and interact with it. Use this to direct their attention to something mid-task. Also navigates your own iframe to the same file. For end-of-turn delivery, use `ready_for_verification` instead — it does this AND returns console errors.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | File path relative to project root |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "show_to_user",
  "parameters": {
    "properties": {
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
