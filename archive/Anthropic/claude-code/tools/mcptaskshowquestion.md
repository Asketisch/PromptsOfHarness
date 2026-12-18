---
tool: McpTaskShowQuestion
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.2.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - cloud-fable-5.2
---

# `McpTaskShowQuestion`

## 1. Description（模型可见描述）

Shows the user the question that a background MCP task is waiting on, and waits a few minutes for their answer, which goes to the task's server. You do not see the question or the answer. Use this tool when a task notification says that a task has a question, and when the user replies that they want to see it. After a call that got no answer, do not call it again for that task until the user writes, unless the call's result says to call again.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | The id of the background MCP task, as its notification gave it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "task_id": {
      "description": "The id of the background MCP task, as its notification gave it.",
      "type": "string"
    }
  },
  "required": [
    "task_id"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
