---
tool: TodoWrite
harness: glm-leaks
source_path: GLM/glm-5.4.md
evidence_paths:
  - GLM/glm-5.4.md
  - GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - glm-5.4
  - zcode-desktop
---

# `TodoWrite`

## 1. Description（模型可见描述）

Create and update a task list for the current session. The list is rendered to the user as your working plan.

- Each todo has `content`, `status` ("pending" | "in_progress" | "completed"), and `priority` ("high" | "medium" | "low").
- Send the full list each call; it replaces the previous one.
- Keep one item `in_progress` at a time and mark it `completed` when done.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `todos` | `array` | Yes | `-` | The complete updated todo list. At most one item may be in_progress at a time. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "todos": {
      "description": "The complete updated todo list. At most one item may be in_progress at a time.",
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "content": {
            "description": "Brief description of the task",
            "type": "string",
            "minLength": 1
          },
          "status": {
            "description": "Current status of the task",
            "type": "string",
            "enum": [
              "pending",
              "in_progress",
              "completed"
            ]
          },
          "priority": {
            "description": "Priority level of the task",
            "type": "string",
            "enum": [
              "high",
              "medium",
              "low"
            ]
          }
        },
        "required": [
          "content",
          "status",
          "priority"
        ],
        "additionalProperties": false
      }
    }
  },
  "required": [
    "todos"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
