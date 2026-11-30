---
tool: terminal_read
harness: deepseek-harness
source_path: packages/experimental/tool-terminal/src/index.ts
evidence_paths:
  - packages/experimental/tool-terminal/src/index.ts
  - snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json
  - snapshots/session/terminal-panel-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `terminal_read`

## 1. Description（模型可见描述）

Read a bounded page of retained output from a persistent terminal without sending input.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `sessionId` | `string` | Yes | `-` | Terminal session id. |
| `offset` | `number` | No | `-` | Newest-relative line offset (default 0). |
| `count` | `number` | No | `-` | Requested line count (default 500; backend caps apply). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      sessionId: { type: 'string', required: true, description: 'Terminal session id.' },
      offset: { type: 'number', description: 'Newest-relative line offset (default 0).' },
      count: { type: 'number', description: 'Requested line count (default 500; backend caps apply).' },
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
        properties: {
          text: { type: 'string', required: true },
          totalLines: { type: 'integer', required: true },
          lineBegin: { type: 'integer', required: true },
          lineEnd: { type: 'integer', required: true },
          truncated: { type: 'boolean', required: true },
        },
      },
      render: (_args, value) => [{ type: 'text', text: renderRead(value, maxResultBytes) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.
