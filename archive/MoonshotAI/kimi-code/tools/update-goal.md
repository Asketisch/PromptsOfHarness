---
tool: update-goal
harness: kimi-code
source_path: packages/agent-core-v2/src/features/goal/tools/update-goal/update-goal.md
evidence_paths:
  - packages/agent-core-v2/src/features/goal/tools/update-goal/update-goal.md
  - packages/agent-core-v2/src/features/goal/tools/update-goal/update-goal.ts
  - packages/agent-core-v2/src/features/goal/tools/update-goal/updateGoalTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `update-goal`

## 1. Description（模型可见描述）

Set the status of the current goal. `active` resumes a paused or blocked goal when the user explicitly asks you to work on it again. `complete` and `blocked` end autonomous work: while a goal is active, its full reminder states exactly when each one is warranted; later reminders keep the current goal state and point back to those rules. Follow them, and do not call this tool merely because you finished a slice of work. After `complete` or `blocked`, write the completion summary or the blocker explanation in your next message.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `status` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    status: z
      .enum(['active', 'complete', 'blocked'])
      .describe(
        'The lifecycle status to set for the current goal. Use `blocked` for impossible, unsafe, or contradictory objectives, or after the same non-terminal blocking condition repeats for at least 3 consecutive goal turns.',
      ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
