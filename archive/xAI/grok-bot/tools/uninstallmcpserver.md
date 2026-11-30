---
tool: UninstallMcpServer
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UninstallMcpServer`

## 1. Description（模型可见描述）

**Description:**

Remove ONE custom MCP server by its server identifier. A custom server is one added with AddMcpServer, not one that came from a plugin. This is destructive and deletes the server with all of its accounts, so confirm with the user via a question widget first. A server the listing marks `plugin=<id>` came from a marketplace plugin. Removing it would uninstall that WHOLE plugin, which this tool refuses. Use UninstallPlugin for those so the confirmation can disclose the full scope.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server_id` | `string` | Yes | `-` | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "server_id": {
      "description": "The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "server_id"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
