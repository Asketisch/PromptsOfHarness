---
tool: get-goal
harness: kimi-code
source_path: packages/agent-core-v2/src/features/goal/tools/get-goal/get-goal.md
evidence_paths:
  - packages/agent-core-v2/src/features/goal/tools/get-goal/get-goal.md
  - packages/agent-core-v2/src/features/goal/tools/get-goal/get-goal.ts
  - packages/agent-core-v2/src/features/goal/tools/get-goal/getGoalTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `get-goal`

## 1. Description（模型可见描述）

Read the current goal: its objective, completion criterion, status, budgets with what remains of each, and the terminal reason once it has stopped. Returns `{ "goal": null }` when there is no current goal.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
