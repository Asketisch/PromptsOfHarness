---
tool: list_session
harness: deepseek-harness
source_path: packages/session-query/tool-session-list/src/index.ts
evidence_paths:
  - packages/session-query/tool-session-list/src/index.ts
  - snapshots/session/session-list-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `list_session`

## 1. Description（模型可见描述）

List non-subagent sessions by latest human prompt time, newest first, then by ID. Returns IDs, available titles, and ISO creation and update times. Missing activity metadata uses creation time; unavailable titles are null.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `workspace_id` | `string` | No | `-` | Workspace ID from list_workspace. Lists only its member sessions. Omit to list sessions in every workspace and outside all workspaces. |
| `archived` | `boolean` | No | `-` | Return only archived sessions when true, otherwise only unarchived sessions. Defaults to false. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      workspace_id: { type: 'string', description: 'Workspace ID from list_workspace. Lists only its member sessions. Omit to list sessions in every workspace and outside all workspaces.' },
      archived: { type: 'boolean', description: 'Return only archived sessions when true, otherwise only unarchived sessions. Defaults to false.' },
      ...pagination,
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
        type: 'array',
        items: {
          type: 'object',
          additionalProperties: false,
          properties: {
            session_id: { type: 'string', required: true },
            title: { oneOf: [{ type: 'string' }, { type: 'null' }], required: true },
            created_at: { type: 'string', required: true, description: 'ISO 8601 creation time.' },
            updated_at: { type: 'string', required: true, description: 'ISO 8601 latest human prompt time, or creation time when unavailable.' },
          },
        },
      },
      render: (_args, value) => [{ type: 'text', text: JSON.stringify(value) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/session-list-tools/tool-schemas.expected.json`.
