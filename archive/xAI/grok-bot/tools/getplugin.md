---
tool: GetPlugin
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `GetPlugin`

## 1. Description（模型可见描述）

**Description:**

Full detail for one plugin by its STABLE plugin id (from SearchPlugins): what it includes (connectors, skills), its install state, any setup fields InstallPlugin needs (with required/secret flags), and the installed MCP servers backing it. Read this before installing a plugin with setup fields, and before uninstalling (to know the full scope you must disclose). Using a connector GetDynamicTools already lists does not need it. Read-only.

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
