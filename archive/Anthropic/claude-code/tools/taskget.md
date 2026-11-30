---
tool: TaskGet
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
  - desktop-fable-5
  - haiku-4.5
  - opus-4.6
  - opus-4.7
  - sonnet-4.6
---

# `TaskGet`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Use this tool to retrieve a task by its ID from the task list.

### When to Use This Tool

- When you need the full description and context before starting work on a task
- To understand task dependencies (what it blocks, what blocks it)
- After being assigned a task, to get complete requirements

### Output

Returns full task details:
- **subject**: Task title
- **description**: Detailed requirements and context
- **status**: 'pending', 'in_progress', or 'completed'
- **blocks**: Tasks waiting on this one to complete
- **blockedBy**: Tasks that must complete before this one can start

### Tips

- After fetching a task, verify its blockedBy list is empty before beginning work.
- Use TaskList to see all tasks in summary form.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `TaskGetInput` / `TaskGetOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `taskId` | `string` | Yes | `-` | The ID of the task to retrieve |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "taskId": {
      "description": "The ID of the task to retrieve",
      "type": "string"
    }
  },
  "required": [
    "taskId"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `TaskGetOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `task` (`{ id: string; subject: string; description: string; status: "pending" | "in_progress" |...`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface TaskGetOutput {
  task: {
    id: string;
    subject: string;
    description: string;
    status: "pending" | "in_progress" | "completed";
    blocks: string[];
    blockedBy: string[];
  } | null;
}
```

</details>
