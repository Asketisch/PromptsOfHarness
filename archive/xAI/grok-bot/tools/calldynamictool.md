---
tool: CallDynamicTool
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `CallDynamicTool`

## 1. Description（模型可见描述）

**Description:**

Invoke one tool from a dynamic namespace, e.g. an MCP server. IMPORTANT: Always call GetDynamicTools for this namespace/tool before calling to ensure correct parameters. Set mcpDetails only for tools from external MCP namespaces; omit it for first-party tools in the cursor namespace.

Example:

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "namespace": "my-namespace",
  "toolName": "search",
  "mcpDetails": {
    "description": "Search the public docs for the example API"
  },
  "arguments": {
    "query": "example",
    "limit": 10
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
