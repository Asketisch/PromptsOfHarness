---
tool: list_workspace
harness: deepseek-harness
source_path: packages/session-query/tool-session-list/src/index.ts
evidence_paths:
  - packages/session-query/tool-session-list/src/index.ts
  - snapshots/session/session-list-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `list_workspace`

## 1. Description（模型可见描述）

List workspaces in registry order, including empty workspaces. Returns IDs, titles, paths, and creation and update times.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | Maximum entries to return, from 1 to 100. Defaults to 20. |
| `offset` | `integer` | No | `-` | Number of matching entries to skip. Defaults to 0. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "limit": {
      "type": "integer",
      "description": "Maximum entries to return, from 1 to 100. Defaults to 20."
    },
    "offset": {
      "type": "integer",
      "description": "Number of matching entries to skip. Defaults to 0."
    }
  }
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
            workspace_id: { type: 'string', required: true },
            title: { type: 'string', required: true },
            path: { type: 'string', required: true },
            created_at: { type: 'string', required: true, description: 'ISO 8601 creation time.' },
            updated_at: { type: 'string', required: true, description: 'ISO 8601 update time.' },
          },
        },
      },
      render: (_args, value) => [{ type: 'text', text: JSON.stringify(value) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/session-list-tools/tool-schemas.expected.json`.
