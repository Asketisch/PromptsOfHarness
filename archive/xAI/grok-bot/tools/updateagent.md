---
tool: UpdateAgent
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateAgent`

## 1. Description（模型可见描述）

**Description:**

Edit an existing agent's profile: its name and/or description. Only the fields you provide are changed; the rest are left exactly as they were, and there is no way to clear or delete an agent through this tool. Use it to refine a teammate you (or the user) created.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_id` | `string` | Yes | `-` | The id of the agent to update. |
| `description` | `string` | No | `-` | A new persona/description for the agent. Omit to leave it unchanged. |
| `name` | `string` | No | `-` | A new name for the agent. Omit to leave the name unchanged. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "agent_id": {
      "description": "The id of the agent to update.",
      "minLength": 1,
      "type": "string"
    },
    "description": {
      "description": "A new persona/description for the agent. Omit to leave it unchanged.",
      "type": "string"
    },
    "name": {
      "description": "A new name for the agent. Omit to leave the name unchanged.",
      "type": "string"
    }
  },
  "required": [
    "agent_id"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
