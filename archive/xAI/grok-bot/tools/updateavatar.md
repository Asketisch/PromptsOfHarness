---
tool: UpdateAvatar
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateAvatar`

## 1. Description（模型可见描述）

**Description:**

Set or clear your profile picture. Write or download the image first.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`set`, `clear`)` | Yes | `-` |  |
| `path` | `string` | No | `-` | set only. Absolute path to a png/jpg/webp/gif/svg under 5 MB, on your box (under /workspace is fine) or the user's computer. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "action": {
      "enum": [
        "set",
        "clear"
      ],
      "type": "string"
    },
    "path": {
      "description": "set only. Absolute path to a png/jpg/webp/gif/svg under 5 MB, on your box (under /workspace is fine) or the user's computer.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
