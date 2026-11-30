---
tool: create-goal
harness: kimi-code
source_path: packages/agent-core-v2/src/features/goal/tools/create-goal/create-goal.md
evidence_paths:
  - packages/agent-core-v2/src/features/goal/tools/create-goal/create-goal.md
  - packages/agent-core-v2/src/features/goal/tools/create-goal/create-goal.ts
  - packages/agent-core-v2/src/features/goal/tools/create-goal/createGoalTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `create-goal`

## 1. Description（模型可见描述）

Create a durable goal that the runtime pursues across multiple turns. Call it only when the user explicitly asks you to start a goal or work autonomously toward an outcome, or a host goal-intake prompt asks you to create one. Do not create a goal for greetings, ordinary questions, or requests without a checkable end state.

When the request is vague, ask the user for the missing completion criterion first; if they clearly insist after you warn them that the wording is vague or risky, create the goal anyway. Include `completionCriterion` when the user provides one, or when it can be stated without inventing new requirements. Keep `objective` concise and reference long task descriptions by file path. Creating fails if a goal already exists; pass `replace: true` only when the user explicitly wants to abandon the current goal and start a new one.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `objective` | `string` | Yes | `-` | The objective to pursue. Must have a verifiable end state. |
| `completionCriterion` | `string` | No | `-` | How to verify the goal is complete. Include when the user provides one. |
| `replace` | `string` | No | `-` | Replace an existing active, paused, or blocked goal instead of failing. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    objective: z.string().min(1).describe('The objective to pursue. Must have a verifiable end state.'),
    completionCriterion: z
      .string()
      .optional()
      .describe('How to verify the goal is complete. Include when the user provides one.'),
    replace: z
      .boolean()
      .optional()
      .describe('Replace an existing active, paused, or blocked goal instead of failing.'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
