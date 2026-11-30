---
tool: request_shutdown
harness: qwen-code
source_path: packages/core/src/tools/request-shutdown.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `request_shutdown`

## 1. Description（模型可见描述）

Ask a teammate to finish its current work and wind down. ' +
        'The teammate replies "shutdown_approved" or "shutdown_rejected: <reason>". ' +
        'Once a shutdown is pending the teammate is excluded from automatic task assignment. ' +
        'Leader-only. To send a teammate ordinary text, use send_message instead.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `to` | `string` | Yes | `-` | Teammate name to wind down (bare name, no @). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          to: {
            type: 'string',
            description: 'Teammate name to wind down (bare name, no @).',
          },
        },
        required: ['to'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
