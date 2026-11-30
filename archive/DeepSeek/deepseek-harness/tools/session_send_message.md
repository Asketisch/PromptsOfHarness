---
tool: session_send_message
harness: deepseek-harness
source_path: packages/session/tool-session-control/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `session_send_message`

## 1. Description（模型可见描述）

Send a message to an independent session. Use this tool only when the user explicitly asks you to send a message to another session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `string` | Yes | `-` | The target session ID. |
| `message` | `string` | Yes | `-` | Nonblank message to deliver. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      session_id: {
        type: 'string',
        required: true,
        description: 'The target session ID.',
      },
      message: {
        type: 'string',
        required: true,
        description: 'Nonblank message to deliver.',
      },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        type: 'object',
        additionalProperties: false,
        properties: { message_id: { type: 'string', required: true } },
      },
      render: (_args, value) => [{ type: 'text', text: JSON.stringify(value) }],
    }
```

</details>
