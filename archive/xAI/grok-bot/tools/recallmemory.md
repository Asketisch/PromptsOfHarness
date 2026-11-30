---
tool: RecallMemory
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `RecallMemory`

## 1. Description（模型可见描述）

**Description:**

Search your durable memory for facts that are not in the memory section of your prompt: older log entries, notes that have aged out of the recent slice, and shared user facts recorded by any of this user's assistants.  
Read-only. Results list each fact with its date, tier (profile | log) and, for shared facts, which assistant learned it.  
To add or drop a fact use UpdateMemory. Prefer this tool over grepping memory folders.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | Maximum facts to return (default 20, max 50). |
| `query` | `string` | Yes | `-` | What to look for. Facts sharing distinctive words with the query rank first; when nothing overlaps (short identifiers like a ticket id or an acronym) a literal case-insensitive substring match is used instead. |
| `scope` | `string (`agent`, `user`, `all`)` | No | `-` | Which memory to search: "agent" is your own memory, "user" is the shared user memory every assistant of this user contributes to, "all" (default) is both. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "limit": {
      "description": "Maximum facts to return (default 20, max 50).",
      "maximum": 50,
      "minimum": 1,
      "type": "integer"
    },
    "query": {
      "description": "What to look for. Facts sharing distinctive words with the query rank first; when nothing overlaps (short identifiers like a ticket id or an acronym) a literal case-insensitive substring match is used instead.",
      "minLength": 1,
      "type": "string"
    },
    "scope": {
      "description": "Which memory to search: "agent" is your own memory, "user" is the shared user memory every assistant of this user contributes to, "all" (default) is both.",
      "enum": [
        "agent",
        "user",
        "all"
      ],
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
