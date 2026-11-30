---
tool: schedule_list
harness: deepseek-harness
source_path: packages/schedule/tool-schedule/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `schedule_list`

## 1. Description（模型可见描述）

true for active tasks only; false for paused and ended tasks only; omitted for all tasks.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `active` | `boolean` | No | `-` | true for active tasks only; false for paused and ended tasks only; omitted for all tasks. |
| `limit` | `integer` | No | `-` | Page size from 1 to ${MAX_LIST_LIMIT}; defaults to ${DEFAULT_LIST_LIMIT}. |
| `offset` | `integer` | No | `-` | Number of tasks to skip; defaults to 0. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      active: {
        type: 'boolean',
        description: 'true for active tasks only; false for paused and ended tasks only; omitted for all tasks.',
      },
      limit: { type: 'integer', description: `Page size from 1 to ${MAX_LIST_LIMIT}; defaults to ${DEFAULT_LIST_LIMIT}.` },
      offset: { type: 'integer', description: 'Number of tasks to skip; defaults to 0.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{ schema: LIST_OUTPUT_SCHEMA, render: renderValue }
```

</details>
