---
tool: send_message
harness: qwen-code
source_path: packages/core/src/tools/send-message.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `send_message`

## 1. Description（模型可见描述）

Dynamically built via `sendMessageDescription(config)`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `to` | `string` | No | `-` | Recipient: a known teammate name, "*" for Agent Team broadcast, or another Qwen Code session's destination name. |
| `task_id` | `string` | No | `-` | The ID of the background task (from the launch response, a recovered paused task, or a completed task to continue). |
| `message` | `string` | Yes | `-` | Message text to send. |
| `summary` | `string` | No | `-` | Optional 5-10 word summary for UI display. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          to: {
            type: 'string',
            description:
              'Recipient: a known teammate name, "*" for Agent Team broadcast, or another Qwen Code session\'s destination name.',
          },
          task_id: {
            type: 'string',
            description:
              'The ID of the background task (from the launch response, a recovered paused task, or a completed task to continue).',
          },
          message: {
            type: 'string',
            description: 'Message text to send.',
            // An empty message is nothing to deliver; the peer wire
            // contract drops it silently, so refuse it at the boundary.
            minLength: 1,
            // Cap message size so a teammate can't grow the
            // recipient's inbox file unboundedly with a single send.
            maxLength: 65536,
          },
          summary: {
            type: 'string',
            description: 'Optional 5-10 word summary for UI display.',
          },
        },
        required: ['message'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
