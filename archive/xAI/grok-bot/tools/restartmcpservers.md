---
tool: RestartMcpServers
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `RestartMcpServers`

## 1. Description（模型可见描述）

**Description:**

Restart (reconnect) the installed MCP servers. This is useful when a server is stuck, errored, or you just finished authenticating one. Confirm with the user first if a server is mid-task.

**Parameters:**

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {},
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
