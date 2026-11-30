---
tool: CreateAgent
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `CreateAgent`

## 1. Description（模型可见描述）

**Description:**

Create a new agent (a new teammate assistant) for your user, with a name, an optional persona/description, and an optional sidebar section id from ListSections. Returns the new agent's id so you can immediately message it with SendToAgent. Use this to spin up a focused teammate for a job. You have no tool to delete an agent, so only create one when it is genuinely useful; the user can delete an agent themselves from the sidebar (right-click the agent, then "Delete").

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `description` | `string` | No | `-` | The new agent's persona / instructions: what it is for and how it should behave. This becomes its profile and shapes its replies. Optional but strongly recommended. |
| `name` | `string` | Yes | `-` | A short, human-readable name for the new agent. |
| `section_id` | `string` | No | `-` | Optional sidebar section id from ListSections. Omit it to leave the new agent unassigned. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "description": {
      "description": "The new agent's persona / instructions: what it is for and how it should behave. This becomes its profile and shapes its replies. Optional but strongly recommended.",
      "type": "string"
    },
    "name": {
      "description": "A short, human-readable name for the new agent.",
      "minLength": 1,
      "type": "string"
    },
    "section_id": {
      "description": "Optional sidebar section id from ListSections. Omit it to leave the new agent unassigned.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
