---
tool: McpTaskCheck
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.2.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - cloud-fable-5.2
  - desktop-fable-5.2
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `McpTaskCheck`

## 1. Description（模型可见描述）

Asks the MCP server one time for the status of a background MCP task, also of one that was stopped. Use it only when the user asks about the task: how it is going, whether it has finished, or whether a stop worked. Never use it to wait for a task or to poll it: the result comes in a task notification.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | The id of the background task, the same as for TaskStop. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "task_id": {
      "description": "The id of the background task, the same as for TaskStop.",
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
