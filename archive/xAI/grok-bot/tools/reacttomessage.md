---
tool: ReactToMessage
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `ReactToMessage`

## 1. Description（模型可见描述）

**Description:**

React to one of the user's messages with a single emoji tapback, shown as a small pill on their message. Use it rarely and mirror the user: if they don't use emoji, almost never react. It suits something funny, good news, or a moment where a quick 👍 beats a sentence, never a request you haven't answered and never just to seem friendly. Reacting with the same emoji again removes it.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `emoji` | `string` | Yes | `-` | One common emoji. |
| `end_turn` | `boolean` | No | `-` | Set true when this reaction is your whole reply; a successful reaction then ends the turn. Omit it if you still need to SendToUser or keep working, and don't make this call in parallel with other work. |
| `message_address` | `string` | Yes | `-` | The [t3u]-style address of the user's message; never one of your own sends. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "emoji": {
      "description": "One common emoji.",
      "maxLength": 16,
      "minLength": 1,
      "type": "string"
    },
    "end_turn": {
      "description": "Set true when this reaction is your whole reply; a successful reaction then ends the turn. Omit it if you still need to SendToUser or keep working, and don't make this call in parallel with other work.",
      "type": "boolean"
    },
    "message_address": {
      "description": "The [t3u]-style address of the user's message; never one of your own sends.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "message_address",
    "emoji"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
