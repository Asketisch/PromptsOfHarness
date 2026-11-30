---
tool: present
harness: deepseek-harness
source_path: packages/deliverables/tool-present/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `present`

## 1. Description（模型可见描述）

Declare existing files as final deliverables for the user.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `files` | `array` | Yes | `-` | Usually the 1-2 most important deliverables; at most 4 per call. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      files: {
        type: 'array', required: true,
        // 4 is the recommended per-call count; `maxFiles` is the enforced ceiling above it.
        description: 'Usually the 1-2 most important deliverables; at most 4 per call.',
        items: {
          type: 'object', additionalProperties: false,
          properties: {
            path: { type: 'string', required: true, description: 'Path of an existing regular file. Relative paths use the Session working directory.' },
            description: { type: 'string', description: 'Brief description for the user.' },
          },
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
      schema: {
        type: 'object', additionalProperties: false,
        properties: {
          turn: { type: 'integer', required: true },
          files: {
            type: 'array', required: true,
            items: {
              type: 'object', additionalProperties: false,
              properties: {
                path: { type: 'string', required: true },
                description: { type: 'string' },
              },
            },
          },
        },
      },
      render: (_args, value) => [{ type: 'text', text: value.files.map(file => `Presented ${file.path}`).join('\n') }],
    }
```

</details>
