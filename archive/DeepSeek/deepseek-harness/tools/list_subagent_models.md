---
tool: list_subagent_models
harness: deepseek-harness
source_path: packages/subagent/tool-subagent/src/list-models.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `list_subagent_models`

## 1. Description（模型可见描述）

Inspect the routes available for explicit subagent model selection. No arguments: authorized providers.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `provider` | `string` | No | `-` | Provider id from the no-argument listing. |
| `model` | `string` | No | `-` | Exact model id; requires provider. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      provider: {
        type: 'string',
        description: 'Provider id from the no-argument listing.',
      },
      model: {
        type: 'string',
        description: 'Exact model id; requires provider.',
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
      schema: { type: 'string' },
      render: (_args, result) => [{ type: 'text', text: result }],
    }
```

</details>
