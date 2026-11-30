---
tool: terminal_signal
harness: deepseek-harness
source_path: packages/experimental/tool-terminal/src/index.ts
evidence_paths:
  - packages/experimental/tool-terminal/src/index.ts
  - snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json
  - snapshots/session/terminal-panel-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `terminal_signal`

## 1. Description（模型可见描述）

Send an allowed signal to the current foreground process group of a persistent terminal.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `sessionId` | `string` | Yes | `-` | Terminal session id. |
| `signal` | `string` | Yes | `-` | Signal to deliver. Shell-targeted SIGKILL is rejected; use terminal_close. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      sessionId: { type: 'string', required: true, description: 'Terminal session id.' },
      signal: { type: 'string', required: true, enum: ['SIGINT', 'SIGTERM', 'SIGKILL', 'SIGTSTP', 'SIGHUP'], description: 'Signal to deliver. Shell-targeted SIGKILL is rejected; use terminal_close.' },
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
          delivered: { type: 'boolean', required: true, const: true },
          targetPgid: { type: 'integer', required: true },
        },
      },
      render: (args, value) => [{ type: 'text', text: `delivered ${args.signal} to foreground process group ${value.targetPgid}` }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.
