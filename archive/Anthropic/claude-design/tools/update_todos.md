---
tool: update_todos
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `update_todos`

## 1. Description（模型可见描述）

Track your task list. Call whenever you have more than one discrete task or a long-running/multi-step job — early to lay out the plan, again as you complete, add, or remove tasks. Operations: add (name) / complete (id) / remove (id). The tool is just for you and the user's progress display — call it and your next action in the same block; no need to wait.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operations` | `string (`add`, `remove`, `complete`)` | No | `-` | Changes to apply to the todo list |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "update_todos",
  "parameters": {
    "properties": {
      "operations": {
        "description": "Changes to apply to the todo list",
        "items": {
          "properties": {
            "id": {
              "description": "Id of an existing task (required for "remove" and "complete")",
              "type": "string"
            },
            "name": {
              "description": "Task description (required for "add")",
              "type": "string"
            },
            "type": {
              "description": "Operation type",
              "enum": [
                "add",
                "remove",
                "complete"
              ],
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "type": "array"
      }
    },
    "required": [
      "operations"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
