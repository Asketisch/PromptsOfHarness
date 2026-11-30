---
tool: schedule_create
harness: deepseek-harness
source_path: packages/schedule/tool-schedule/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `schedule_create`

## 1. Description（模型可见描述）

Instruction delivered at each occurrence.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | `string` | Yes | `-` |  |
| `prompt` | `string` | Yes | `-` | Instruction delivered at each occurrence. |
| `rrule` | `string` | Yes | `-` |  |
| `target` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      title: {
        type: 'string',
        required: true,
        description: TITLE_HELP,
      },
      prompt: { type: 'string', required: true, description: 'Instruction delivered at each occurrence.' },
      rrule: { type: 'string', required: true, description: RRULE_HELP },
      target: { type: 'string', required: true, enum: TARGET_CHOICES, description: targetDescription },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{ schema: CREATE_OUTPUT_SCHEMA, render: renderValue }
```

</details>
