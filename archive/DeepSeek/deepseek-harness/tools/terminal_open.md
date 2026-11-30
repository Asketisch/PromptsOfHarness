---
tool: terminal_open
harness: deepseek-harness
source_path: packages/experimental/tool-terminal/src/index.ts
evidence_paths:
  - packages/experimental/tool-terminal/src/index.ts
  - snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json
  - snapshots/session/terminal-panel-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `terminal_open`

## 1. Description（模型可见描述）

Create a persistent, owner-isolated terminal session from a registered backend type. Use this for shell or REPL state that must survive across tool calls.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | `-` | Registered terminal backend type, usually "shell". |
| `name` | `string` | No | `-` | Optional owner-local display name such as "main" or "gdb". |
| `cwd` | `string` | No | `-` | Initial working directory, relative to the Session current directory when not absolute. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      type: { type: 'string', required: true, description: 'Registered terminal backend type, usually "shell".' },
      name: { type: 'string', description: 'Optional owner-local display name such as "main" or "gdb".' },
      cwd: { type: 'string', description: 'Initial working directory, relative to the Session current directory when not absolute.' },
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
          ...SESSION_SNAPSHOT_PROPERTIES,
          motd: { type: 'string', required: true },
        },
      },
      render: (_args, value) => [{ type: 'text', text: renderSpawn(value, maxResultBytes) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.
