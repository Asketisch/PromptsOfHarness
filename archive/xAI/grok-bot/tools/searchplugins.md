---
tool: SearchPlugins
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `SearchPlugins`

## 1. Description（模型可见描述）

**Description:**

Search the plugins the user could install (or already has): marketplace plugins bundling connectors and skills. Say what you're looking for in natural language and results come back ranked by relevance, each with its STABLE plugin id, install state, and what it includes. Use this to discover a capability (Linear, Notion, writing Word documents, …) that GetDynamicTools does not already list, or to check whether a plugin is installed. Using a connector GetDynamicTools already lists needs no search: it has the connector's identifier, status, and tools. Inspect one result with GetPlugin. This is read-only and never needs the user's permission.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | No | `-` | Optional. What you're looking for, in natural language (e.g. "manage linear issues" or "write word documents"). Results come back ranked by relevance. Omit to list the whole catalog. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "query": {
      "description": "Optional. What you're looking for, in natural language (e.g. "manage linear issues" or "write word documents"). Results come back ranked by relevance. Omit to list the whole catalog.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
