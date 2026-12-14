---
tool: list_host
harness: deepseek-harness
source_path: packages/experimental/tool-exec-host/src/list-host.ts
evidence_paths:
  - packages/experimental/tool-exec-host/src/list-host.ts
  - snapshots/session/list-host/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `list_host`

## 1. Description（模型可见描述）

List the configured hosts and their display names.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        type: 'array',
        items: {
          type: 'object',
          additionalProperties: false,
          properties: {
            host: { type: 'string', required: true },
            displayName: { type: 'string', required: true },
          },
        },
      },
      render: (_args, hosts) => [{
        type: 'text',
        text: ['Available hosts:', ...hosts.map(({ host, displayName }) => `${JSON.stringify(host)} (${JSON.stringify(displayName)})`)].join('\n'),
      }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/list-host/tool-schemas.expected.json`.
