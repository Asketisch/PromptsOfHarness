---
tool: schedule_edit
harness: deepseek-harness
source_path: packages/schedule/tool-schedule/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `schedule_edit`

## 1. Description（模型可见描述）

Task id.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Task id. |
| `action` | `string` | Yes | `-` | update applies the provided fields, at least one; delete removes the task. |
| `title` | `string` | No | `-` |  |
| `prompt` | `string` | No | `-` | New instruction delivered at each occurrence. |
| `rrule` | `string` | No | `-` | New recurrence in the schedule_create rrule format. |
| `target` | `string` | No | `-` | Omit to retain the destination and its creation settings. |
| `active` | `boolean` | No | `-` | false pauses the task; true resumes only if its timing has a future occurrence. |
| `expectedUpdatedAt` | `string` | No | `-` | updatedAt from the latest result that returned this task; |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      id: { type: 'string', required: true, description: 'Task id.' },
      action: {
        type: 'string',
        required: true,
        enum: ['update', 'delete'],
        description: 'update applies the provided fields, at least one; delete removes the task.',
      },
      title: { type: 'string', description: TITLE_HELP },
      prompt: { type: 'string', description: 'New instruction delivered at each occurrence.' },
      rrule: { type: 'string', description: 'New recurrence in the schedule_create rrule format.' },
      target: { type: 'string', enum: TARGET_CHOICES, description: 'Omit to retain the destination and its creation settings. '
        + 'Providing target replaces them; new_once reserves a different Session. New targets capture this Session\'s '
        + 'working directory and preset. Choices are the same as schedule_create.' },
      active: { type: 'boolean', description: 'false pauses the task; true resumes only if its timing has a future occurrence. '
        + 'Otherwise provide a new rrule.' },
      expectedUpdatedAt: {
        type: 'string',
        description: 'updatedAt from the latest result that returned this task; '
          + 'if the task changed after that result, the result is schedule_conflict and nothing changes.',
      },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{ schema: EDIT_OUTPUT_SCHEMA, render: renderValue }
```

</details>
