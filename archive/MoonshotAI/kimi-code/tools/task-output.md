---
tool: task-output
harness: kimi-code
source_path: packages/agent-core-v2/src/features/task/tools/task-output/task-output.md
evidence_paths:
  - packages/agent-core-v2/src/features/task/tools/task-output/task-output.md
  - packages/agent-core-v2/src/features/task/tools/task-output/task-output.ts
  - packages/agent-core-v2/src/features/task/tools/task-output/taskOutputTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `task-output`

## 1. Description（模型可见描述）

Retrieve a non-blocking snapshot of a running or completed background task.

Use after `Bash(run_in_background=true)`, `Agent(run_in_background=true)`, or `AskUserQuestion(background=true)` to check progress or read completed output. Prefer automatic completion notifications over polling. If your next step depends on task completion, run the task in the foreground instead.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | The background task ID to inspect. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  task_id: z.string().describe('The background task ID to inspect.'),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
