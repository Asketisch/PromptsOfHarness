---
tool: schedule_view
harness: deepseek-harness
source_path: packages/schedule/tool-schedule/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `schedule_view`

## 1. Description（模型可见描述）

Task id.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Task id. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      id: { type: 'string', required: true, description: 'Task id.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{ schema: VIEW_OUTPUT_SCHEMA, render: renderValue }
```

</details>
