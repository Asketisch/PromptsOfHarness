---
tool: task_list
harness: qwen-code
source_path: packages/core/src/tools/task-list.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `task_list`

## 1. Description（模型可见描述）

List tasks in the team task list. ' +
        'All filter parameters are optional.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `status` | `string` | No | `-` | Filter by task status. |
| `owner` | `string` | No | `-` | Filter by owner agent name. |
| `blockedBy` | `string` | No | `-` | Filter for tasks blocked by this task ID. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          status: {
            type: 'string',
            enum: ['pending', 'in_progress', 'completed'],
            description: 'Filter by task status.',
          },
          owner: {
            type: 'string',
            description: 'Filter by owner agent name.',
          },
          blockedBy: {
            type: 'string',
            description: 'Filter for tasks blocked by this task ID.',
          },
        },
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
