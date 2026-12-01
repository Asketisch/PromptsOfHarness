---
tool: update_goal
harness: minimax-code
source_path: packages/agent-modules/goal/src/tool-defs.ts
schema_origin: typebox
output_contract: tool-result-with-metadata
---

# `update_goal`

## 1. Description（模型可见描述）

Propose a terminal status for the existing goal, or—only when explicitly requested by the user or explicitly written in the goal objective—update its limits (token budget, request limit, time limit).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `mode` | `string` | No | `-` | Which single operation this call performs. Always set this field. `status`: propose a terminal status; every field other than `status` and `summary` is ignored. `token_budget`: update the goal limits; every field other than `token_budget`, `request_limit`, `active_seconds_limit`, `expected_goal_id`, and `expected_updated_at` is ignored. |
| `status` | `string` | No | `-` | Terminal mode only. Set to `complete` only when the objective is achieved and no required work remains. When all executable work is finished and only a passive wait for the user's next arbitrary message remains, treat the wait as a stop condition and set `complete`. An explicit safety or policy refusal may be set to `blocked` immediately and does not require the three-turn threshold. For every other blocker, set to `blocked` only after the same blocking condition has recurred for at least three consecutive goal turns and the agent is at an impasse. After a previously blocked goal is resumed, a safety/policy refusal remains immediate; every other blocker starts a fresh blocked audit. |
| `summary` | `string` | No | `-` | Recommended when status is `complete`: briefly state what was accomplished and where the evidence lives. The host passes this claim to an independent verifier as untrusted data; it is not shown to the user and does not replace the final reply. |
| `token_budget` | `integer` | No | `-` | Budget mode only. New positive integer token cap. Convert the explicit user request to an integer before calling; use null to clear the cap. |
| `request_limit` | `integer` | No | `-` | Budget mode only. New positive integer cap on the goal's model requests (each model call counts as one, wrap-up included); use null to clear it. |
| `active_seconds_limit` | `integer` | No | `-` | Budget mode only. New positive integer cap on the goal's execution time, in seconds (for example 7200 for two hours); use null to clear it. |
| `expected_goal_id` | `string` | No | `-` | Budget mode only. Exact goalId returned by the immediately preceding get_goal call. |
| `expected_updated_at` | `integer` | No | `-` | Budget mode only. Exact updatedAt returned by the immediately preceding get_goal call. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
    mode: Type.Optional(
      Type.Union([Type.Literal('status'), Type.Literal('token_budget')], {
        description:
          'Which single operation this call performs. Always set this field. ' +
          '`status`: propose a terminal status; every field other than `status` and `summary` is ignored. ' +
          '`token_budget`: update the goal limits; every field other than `token_budget`, `request_limit`, `active_seconds_limit`, `expected_goal_id`, and `expected_updated_at` is ignored.',
      }),
    ),
    status: Type.Optional(
      Type.Union([Type.Literal('complete'), Type.Literal('blocked')], {
        description:
          'Terminal mode only. Set to `complete` only when the objective is achieved and no required work remains. ' +
          "When all executable work is finished and only a passive wait for the user's next arbitrary message remains, treat the wait as a stop condition and set `complete`. " +
          'An explicit safety or policy refusal may be set to `blocked` immediately and does not require the three-turn threshold. ' +
          'For every other blocker, set to `blocked` only after the same blocking condition has recurred for at least three consecutive goal turns and the agent is at an impasse. ' +
          'After a previously blocked goal is resumed, a safety/policy refusal remains immediate; every other blocker starts a fresh blocked audit.',
      }),
    ),
    summary: Type.Optional(
      Type.String({
        maxLength: 2_000,
        description:
          'Recommended when status is `complete`: briefly state what was accomplished and where the evidence lives. The host passes this claim to an independent verifier as untrusted data; it is not shown to the user and does not replace the final reply.',
      }),
    ),
    token_budget: Type.Optional(
      Type.Union([
        Type.Integer({
          minimum: 1,
          description:
            'Budget mode only. New positive integer token cap. Convert the explicit user request to an integer before calling; use null to clear the cap.',
        }),
        Type.Null({ description: 'Budget mode only. Clear the current token cap.' }),
      ]),
    ),
    request_limit: Type.Optional(
      Type.Union([
        Type.Integer({
          minimum: 1,
          description:
            "Budget mode only. New positive integer cap on the goal's model requests (each model call counts as one, wrap-up included); use null to clear it.",
        }),
        Type.Null({ description: "Budget mode only. Clear the goal's own request limit." }),
      ]),
    ),
    active_seconds_limit: Type.Optional(
      Type.Union([
        Type.Integer({
          minimum: 1,
          description:
            "Budget mode only. New positive integer cap on the goal's execution time, in seconds (for example 7200 for two hours); use null to clear it.",
        }),
        Type.Null({ description: "Budget mode only. Clear the goal's own time limit." }),
      ]),
    ),
    expected_goal_id: Type.Optional(
      Type.String({
        minLength: 1,
        description:
          'Budget mode only. Exact goalId returned by the immediately preceding get_goal call.',
      }),
    ),
    expected_updated_at: Type.Optional(
      Type.Integer({
        minimum: 0,
        description:
          'Budget mode only. Exact updatedAt returned by the immediately preceding get_goal call.',
      }),
    ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `{ content, details }` structured goal result.
