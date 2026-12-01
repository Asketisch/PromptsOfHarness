---
tool: create_goal
harness: minimax-code
source_path: packages/agent-modules/goal/src/tool-defs.ts
schema_origin: typebox
output_contract: tool-result-with-metadata
---

# `create_goal`

## 1. Description（模型可见描述）

Create a goal only when explicitly requested by the user or system/developer instructions; do not infer goals from ordinary tasks.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `objective` | `string` | Yes | `-` | Required. The concrete objective to start pursuing. This starts a new active goal when no goal exists or replaces the current goal when it is complete. |
| `token_budget` | `integer` | No | `-` | Optional positive token budget for the goal. Omit unless the user explicitly asked for a cap. When set, the runtime automatically marks the goal as `budget_limited` and stops auto-continuation the moment cumulative model tokens reach this value. Token usage counts input, cache writes, cache reads and output of every request, and each request re-reads the cached context, so usage grows much faster than the new text exchanged; size the budget for that. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
    objective: Type.String({
      description:
        'Required. The concrete objective to start pursuing. This starts a new active goal when no goal exists or replaces the current goal when it is complete.',
    }),
    token_budget: Type.Optional(
      Type.Integer({
        minimum: 1,
        description:
          'Optional positive token budget for the goal. Omit unless the user explicitly asked for a cap. ' +
          'When set, the runtime automatically marks the goal as `budget_limited` and stops auto-continuation ' +
          'the moment cumulative model tokens reach this value. ' +
          'Token usage counts input, cache writes, cache reads and output of every request, and each request ' +
          're-reads the cached context, so usage grows much faster than the new text exchanged; size the budget for that.',
      }),
    ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `{ content, details }` structured goal result.
