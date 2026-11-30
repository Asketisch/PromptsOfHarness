---
tool: manage_task
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `manage_task`

## 1. Description（模型可见描述）

Manage the background tasks of this conversation: 'list' the running tasks, check a task's 'status' and recent log output, 'send_input' to a running task, or 'kill' one. Refer to tasks by the TaskId that 'list' reports; keep task references human-readable when talking to the user.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Action` | `string (`list`, `kill`, `status`, `send_input`)` | Yes | `-` | 'list' reports the running tasks; the other actions operate on the task named in TaskId. |
| `TaskId` | `string` | No | `-` | Task to manage, as reported by 'list'. Required for 'kill', 'status' and 'send_input'. |
| `Input` | `string` | No | `-` | Input to deliver to the task. Required for 'send_input'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "manage_task",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Action": {
        "type": "string",
        "enum": [
          "list",
          "kill",
          "status",
          "send_input"
        ],
        "description": "'list' reports the running tasks; the other actions operate on the task named in TaskId."
      },
      "TaskId": {
        "type": "string",
        "description": "Task to manage, as reported by 'list'. Required for 'kill', 'status' and 'send_input'."
      },
      "Input": {
        "type": "string",
        "description": "Input to deliver to the task. Required for 'send_input'."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Action"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
