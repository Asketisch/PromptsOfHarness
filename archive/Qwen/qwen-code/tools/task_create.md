---
tool: task_create
harness: qwen-code
source_path: packages/core/src/tools/task-create.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `task_create`

## 1. Description（模型可见描述）

Create a new task in the team task list. ' +
        'Tasks are automatically assigned to idle teammates.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `subject` | `string` | Yes | `-` | Short title for the task. |
| `description` | `string` | Yes | `-` | Detailed description of the task. |
| `activeForm` | `string` | No | `-` | Present tense label for UI |
| `metadata` | `object` | No | `-` | Optional arbitrary metadata. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          subject: {
            type: 'string',
            description: 'Short title for the task.',
            maxLength: 200,
          },
          description: {
            type: 'string',
            description: 'Detailed description of the task.',
            maxLength: 10000,
          },
          activeForm: {
            type: 'string',
            maxLength: 200,
            description:
              'Present tense label for UI ' + '(e.g., "Running tests").',
          },
          metadata: {
            type: 'object',
            description: 'Optional arbitrary metadata.',
          },
        },
        required: ['subject', 'description'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
