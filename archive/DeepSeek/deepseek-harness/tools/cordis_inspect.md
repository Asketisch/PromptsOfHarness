---
tool: cordis_inspect
harness: deepseek-harness
source_path: packages/extensions/tool-cordis/src/index.ts
evidence_paths:
  - packages/extensions/tool-cordis/src/index.ts
  - snapshots/session/advanced-toolchain-scoped/tool-schemas.expected.json
  - snapshots/session/advanced-toolchain/tool-schemas.expected.json
  - snapshots/session/cordis-inspect-jsdoc/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `cordis_inspect`

## 1. Description（模型可见描述）

### tool-cordis

Inspect runtime APIs before writing or configuring plugins. Omit query to discover providers, methods, and input schemas;

### Replay (advanced-toolchain-scoped)

Inspect runtime APIs before writing or configuring plugins. Omit query to discover providers, methods, and input schemas; then query an exact entry from that directory. Read-only: cannot invoke business Service methods or modify the runtime. Client queries require a connected page.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `object` | Yes | `-` | Provider platform. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      query: {
        type: 'object', additionalProperties: false,
        properties: {
          platform: { type: 'string', required: true, enum: ['host', 'client'], description: 'Provider platform.' },
          provider: { type: 'string', required: true, description: 'Provider ID from the directory.' },
          method: { type: 'string', required: true, description: 'Method name from the directory.' },
          input: { type: 'json', description: "Arguments matching the method's input schema." },
        },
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
      schema: { type: 'json' },
      render: (_args, value) => [{ type: 'text', text: JSON.stringify(value, null, 2) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/advanced-toolchain-scoped/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/advanced-toolchain/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/cordis-inspect-jsdoc/tool-schemas.expected.json`.
