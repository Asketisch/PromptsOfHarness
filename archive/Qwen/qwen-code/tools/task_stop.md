---
tool: task_stop
harness: qwen-code
source_path: packages/core/src/tools/task-stop.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `task_stop`

## 1. Description（模型可见描述）

Stop a background task by its ID. Running agents and shells are cancelled; paused recovered agents are abandoned without resuming them.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | The ID of the background task to stop (from the launch response or notification). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          task_id: {
            type: 'string',
            description:
              'The ID of the background task to stop (from the launch response or notification).',
          },
        },
        required: ['task_id'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
