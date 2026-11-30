---
tool: TodoWrite
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `TodoWrite`

## 1. Description（模型可见描述）

**Description:**

Your task queue: the durable list of everything the user has asked for, across all your parallel streams of work.

When to use:
- The moment a request arrives, record it as a todo before dispatching or starting it.
- Update statuses in real time: in_progress when its work starts, completed the moment its result is delivered to the user, cancelled when the user drops it or changes their mind.
- On every wake (a user message or a finished background task), reconcile the list first: what's running, what landed, what to dispatch next.

States and parallelism:
- pending: not yet started. in_progress: actively being worked, by you or a background worker. completed: result delivered to the user. cancelled: no longer needed.
- SEVERAL todos are normally in_progress at once, one per independent stream running in parallel (each dispatched worker, plus at most one thing you are doing inline). Never serialize independent streams just to keep a single one in_progress.
- Keep the list current rather than perfect: cancel stale items instead of leaving them pending, and prune long-finished ones when the list gets noisy.

Skip it for purely conversational replies and trivial one-step lookups you answer inline immediately.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `merge` | `boolean` | Yes | `-` | Whether to merge the todos with the existing todos. If true, the todos will be merged into the existing todos based on the id field. You can leave unchanged properties undefined. If false, the new todos will replace the existing todos. |
| `todos` | `array` | Yes | `-` | Array of TODO items to update or create |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "merge": {
      "description": "Whether to merge the todos with the existing todos. If true, the todos will be merged into the existing todos based on the id field. You can leave unchanged properties undefined. If false, the new todos will replace the existing todos.",
      "type": "boolean"
    },
    "todos": {
      "description": "Array of TODO items to update or create",
      "items": {
        "properties": {
          "content": {
            "description": "The description/content of the todo item",
            "type": "string"
          },
          "id": {
            "description": "Unique identifier for the TODO item",
            "type": "string"
          },
          "status": {
            "description": "The current status of the TODO item",
            "enum": [
              "pending",
              "in_progress",
              "completed",
              "cancelled"
            ],
            "type": "string"
          }
        },
        "required": [
          "id",
          "content",
          "status"
        ],
        "type": "object"
      },
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "todos",
    "merge"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
