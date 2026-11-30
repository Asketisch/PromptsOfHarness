---
tool: terminal_close
harness: deepseek-harness
source_path: packages/experimental/tool-terminal/src/index.ts
evidence_paths:
  - packages/experimental/tool-terminal/src/index.ts
  - snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json
  - snapshots/session/terminal-panel-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `terminal_close`

## 1. Description（模型可见描述）

Close one persistent terminal and wait until its captured owned process tree is gone.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `sessionId` | `string` | Yes | `-` | Terminal session id. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      sessionId: { type: 'string', required: true, description: 'Terminal session id.' },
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
          sessionId: { type: 'string', required: true },
          outcome: { type: 'string', required: true, enum: ['closed', 'already-closing'] },
        },
      },
      render: (_args, value) => [{
        type: 'text',
        text: value.outcome === 'closed'
          ? `closed terminal session ${value.sessionId}`
          : `terminal session ${value.sessionId} was already closing`,
      }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.
