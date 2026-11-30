---
tool: UninstallPlugin
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UninstallPlugin`

## 1. Description（模型可见描述）

**Description:**

Uninstall a plugin by its STABLE plugin id (from SearchPlugins). This is destructive and removes the WHOLE PLUGIN, meaning its install record and EVERY connector and skill it added, so confirm with the user via a question widget first, and your confirmation must disclose that full scope (list what goes). Plugins required by the user's team cannot be uninstalled.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `plugin_id` | `string` | Yes | `-` | The stable plugin id from SearchPlugins. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "plugin_id": {
      "description": "The stable plugin id from SearchPlugins.",
      "minLength": 1,
      "type": "string"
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
