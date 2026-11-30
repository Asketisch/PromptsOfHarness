---
tool: team_task_list
harness: deepseek-harness
source_path: packages/team/tool-agent-team/src/index.ts
evidence_paths:
  - packages/team/tool-agent-team/src/index.ts
  - snapshots/session/team-targets/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `team_task_list`

## 1. Description（模型可见描述）

List shared tasks, including readiness, owner, revision, blockers, and write-scope warnings.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `status` | `string` | No | `-` | Optional exact status filter. |
| `owner` | `string` | No | `-` | Optional owner agent name filter; cannot be combined with unowned. |
| `unowned` | `boolean` | No | `-` | Filter tasks by whether they have no owner; cannot be combined with owner. |
| `ready` | `boolean` | No | `-` | Optional readiness filter. |
| `cursor` | `integer` | No | `-` | Zero-based result offset. Defaults to 0. |
| `limit` | `integer` | No | `-` | Number of rows, 1 through 100. Defaults to 50. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      status: {
        type: 'string',
        enum: ['pending', 'in_progress', 'completed'],
        description: 'Optional exact status filter.',
      },
      owner: { type: 'string', description: 'Optional owner agent name filter; cannot be combined with unowned.' },
      unowned: { type: 'boolean', description: 'Filter tasks by whether they have no owner; cannot be combined with owner.' },
      ready: { type: 'boolean', description: 'Optional readiness filter.' },
      cursor: { type: 'integer', description: 'Zero-based result offset. Defaults to 0.' },
      limit: { type: 'integer', description: 'Number of rows, 1 through 100. Defaults to 50.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.
