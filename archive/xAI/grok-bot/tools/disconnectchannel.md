---
tool: DisconnectChannel
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `DisconnectChannel`

## 1. Description（模型可见描述）

**Description:**

Disconnect one of your channels; the live connection closes within seconds.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `platform` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "platform": {
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "platform"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
