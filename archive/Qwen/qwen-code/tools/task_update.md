---
tool: task_update
harness: qwen-code
source_path: packages/core/src/tools/task-update.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `task_update`

## 1. Description（模型可见描述）

Update an existing task. Can change status, owner, ' +
        'subject, description, and blocking relationships. ' +
        'Set status to "deleted" to remove a task. ' +
        'Setting status to "in_progress" auto-assigns you ' +
        'as owner if no owner is set.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `taskId` | `string` | No | `-` | ID of the task to update. |
| `status` | `string` | No | `-` | New task status. |
| `owner` | `string` | No | `-` | New owner agent name. |
| `subject` | `string` | No | `-` | Updated task title. |
| `description` | `string` | No | `-` | Updated task description. |
| `activeForm` | `string` | No | `-` | Present tense label for UI. |
| `metadata` | `object` | No | `-` | Metadata to merge. Set a key to null |
| `addBlocks` | `array` | No | `-` | Task IDs that this task blocks. |
| `addBlockedBy` | `array` | No | `-` | Task IDs that block this task. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          taskId: {
            type: 'string',
            description: 'ID of the task to update.',
          },
          status: {
            type: 'string',
            enum: ['pending', 'in_progress', 'completed', 'deleted'],
            description: 'New task status.',
          },
          owner: {
            type: 'string',
            description:
              'New owner agent name. ' + 'Set to empty string to unassign.',
          },
          subject: {
            type: 'string',
            maxLength: 200,
            description: 'Updated task title.',
          },
          description: {
            type: 'string',
            maxLength: 10000,
            description: 'Updated task description.',
          },
          activeForm: {
            type: 'string',
            maxLength: 200,
            description: 'Present tense label for UI.',
          },
          metadata: {
            type: 'object',
            description:
              'Metadata to merge. Set a key to null ' + 'to delete it.',
          },
          addBlocks: {
            type: 'array',
            items: { type: 'string' },
            description: 'Task IDs that this task blocks.',
          },
          addBlockedBy: {
            type: 'array',
            items: { type: 'string' },
            description: 'Task IDs that block this task.',
          },
        },
        required: ['taskId'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
