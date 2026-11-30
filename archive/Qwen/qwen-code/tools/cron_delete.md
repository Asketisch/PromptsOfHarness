---
tool: cron_delete
harness: qwen-code
source_path: packages/core/src/tools/cron-delete.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `cron_delete`

## 1. Description（模型可见描述）

Stop or cancel a cron job previously scheduled with CronCreate, or a pending ' +
        'loop wakeup scheduled with LoopWakeup. Removes cron jobs from the ' +
        `in-memory session store or from ${CRON_TASKS_DISPLAY_PATH} ` +
        '(durable jobs).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Job ID returned by CronCreate or LoopWakeup. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          id: {
            type: 'string',
            description: 'Job ID returned by CronCreate or LoopWakeup.',
          },
        },
        required: ['id'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
