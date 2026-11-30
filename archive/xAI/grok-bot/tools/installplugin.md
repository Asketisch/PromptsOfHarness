---
tool: InstallPlugin
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `InstallPlugin`

## 1. Description（模型可见描述）

**Description:**

Install a plugin by its STABLE plugin id (from SearchPlugins) into the user's Cursor account. Only call this after the user has agreed. Confirm with a question widget first, since installing changes the user's configuration. Idempotent: re-installing an installed plugin is safe. Pass any setup values GetPlugin lists (ask the user for secrets like API keys, never guess). If an installed connector needs authentication, its connect card is shown to the user automatically. Finish unrelated work, then end your turn; you're resumed when they authorize. New tools and skills become available on your next message.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `plugin_id` | `string` | Yes | `-` | The stable plugin id from SearchPlugins. |
| `values` | `object` | No | `-` | Optional setup values keyed by the plugin's field key from GetPlugin (e.g. { "CONTEXT7_API_KEY": "..." }). Provide every required field. Ask the user for any secret you don't already have. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "plugin_id": {
      "description": "The stable plugin id from SearchPlugins.",
      "minLength": 1,
      "type": "string"
    },
    "values": {
      "description": "Optional setup values keyed by the plugin's field key from GetPlugin (e.g. { "CONTEXT7_API_KEY": "..." }). Provide every required field. Ask the user for any secret you don't already have.",
      "type": "object"
    }
  },
  "required": [
    "plugin_id"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
