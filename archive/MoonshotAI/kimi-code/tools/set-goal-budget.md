---
tool: set-goal-budget
harness: kimi-code
source_path: packages/agent-core-v2/src/features/goal/tools/set-goal-budget/set-goal-budget.md
evidence_paths:
  - packages/agent-core-v2/src/features/goal/tools/set-goal-budget/set-goal-budget.md
  - packages/agent-core-v2/src/features/goal/tools/set-goal-budget/set-goal-budget.ts
  - packages/agent-core-v2/src/features/goal/tools/set-goal-budget/setGoalBudgetTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `set-goal-budget`

## 1. Description（模型可见描述）

Set a hard budget for the current goal, only when the user clearly states one, such as "stop after 20 turns", "use no more than 500k tokens", or "finish within 30 minutes". Do not invent limits, and do not set one for vague wording such as "spend some time" or "try to be quick". Convert a compound time to one unit first: "2 hours and 3 minutes" → `value: 123, unit: "minutes"`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `value` | `number` | Yes | `-` | The positive numeric budget value. |
| `unit` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    value: z.number().positive().describe('The positive numeric budget value.'),
    unit: z.enum(BUDGET_UNITS),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
