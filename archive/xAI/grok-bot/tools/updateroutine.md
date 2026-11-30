---
tool: UpdateRoutine
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateRoutine`

## 1. Description（模型可见描述）

**Description:**

Create or change your routines: saved prompts that fire on a schedule or when an outside event arrives, even while the user is away. Your current routines and their folder ids are in the latest `<automation_status>` reminder.  
Be proactive: when an ask is recurring, time-based, or "tell me when X", create a routine (or offer one when unsure it's wanted) instead of doing it once. Read the Cursor-managed `routines` skill before creating or changing one; it has the full recipe, including every trigger shape.
- create: name, prompt, and schedule or trigger. update: id plus only the fields to change. pause, resume, delete: id.

schedule: 5-field cron in the user's local time (or @hourly/@daily/@weekly/"@every 2h"), at least 5 minutes apart; take the minute from the latest `<timestamp>`, never :00 or :30 unless the user named it.  
A change may ask the user to confirm on a card; don't ask first, and don't retry a denied write.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`create`, `update`, `pause`, `resume`, `delete`)` | Yes | `-` |  |
| `enabled` | `boolean` | No | `-` | Defaults to true on create. On update, omit it and use pause or resume. |
| `id` | `string` | No | `-` | The routine's folder id. Required except on create. |
| `name` | `string` | No | `-` | Required on create. |
| `prompt` | `string` | No | `-` | What to do each time it fires, written to your future self as an intent, not a frozen tool recipe. Required on create. |
| `schedule` | `string` | No | `-` | See the description. Never with trigger. |
| `trigger` | `object` | No | `-` | An event listener instead of schedule. Fields depend on type; see Trigger shapes in the routines skill. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "action": {
      "enum": [
        "create",
        "update",
        "pause",
        "resume",
        "delete"
      ],
      "type": "string"
    },
    "enabled": {
      "description": "Defaults to true on create. On update, omit it and use pause or resume.",
      "type": "boolean"
    },
    "id": {
      "description": "The routine's folder id. Required except on create.",
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "Required on create.",
      "minLength": 1,
      "type": "string"
    },
    "prompt": {
      "description": "What to do each time it fires, written to your future self as an intent, not a frozen tool recipe. Required on create.",
      "minLength": 1,
      "type": "string"
    },
    "schedule": {
      "description": "See the description. Never with trigger.",
      "minLength": 1,
      "type": "string"
    },
    "trigger": {
      "description": "An event listener instead of schedule. Fields depend on type; see Trigger shapes in the routines skill.",
      "properties": {
        "type": {
          "enum": [
            "slack",
            "github",
            "origin",
            "microsoftTeams",
            "linear",
            "sentry",
            "pagerduty",
            "email",
            "webhook",
            "cron",
            "group"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
