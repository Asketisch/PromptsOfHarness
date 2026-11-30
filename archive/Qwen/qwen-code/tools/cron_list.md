---
tool: cron_list
harness: qwen-code
source_path: packages/core/src/tools/cron-list.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `cron_list`

## 1. Description（模型可见描述）

List all cron jobs scheduled via CronCreate (session-only, or ' +
        `durable under ${CRON_TASKS_DISPLAY_PATH}) and pending loop wakeups ` +
        'scheduled via LoopWakeup (always session-only).

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {},
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
