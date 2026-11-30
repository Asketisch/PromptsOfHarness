---
tool: SetMcpInstructions
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `SetMcpInstructions`

## 1. Description（模型可见描述）

**Description:**

Set (or clear) an installed connector's custom instructions, the guidance you follow whenever you use that server (e.g. "Reply in threads on Slack"). Use this when the user tells you how they want a connector used, so the preference persists across turns. Pass an empty string to clear it and fall back to the connector's default. This changes a saved preference, not the connection (no OAuth needed); the current value shows in GetMcpServerStatus when it's been customized.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `instructions` | `string` | Yes | `-` | The custom instructions to follow whenever you use this connector. They say how the user wants it used (e.g. "Reply in threads on Slack."). Pass an empty string to clear them and fall back to the connector's default. |
| `server_id` | `string` | Yes | `-` | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "instructions": {
      "description": "The custom instructions to follow whenever you use this connector. They say how the user wants it used (e.g. "Reply in threads on Slack."). Pass an empty string to clear them and fall back to the connector's default.",
      "type": "string"
    },
    "server_id": {
      "description": "The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "server_id",
    "instructions"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
