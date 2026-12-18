---
tool: task-stop
harness: kimi-code
source_path: packages/agent-core-v2/src/features/task/tools/task-stop/task-stop.md
evidence_paths:
  - packages/agent-core-v2/src/features/task/tools/task-stop/task-stop.md
  - packages/agent-core-v2/src/features/task/tools/task-stop/task-stop.ts
  - packages/agent-core-v2/src/features/task/tools/task-stop/taskStopTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `task-stop`

## 1. Description（模型可见描述）

Stop a running background task.

Only use this when a task must genuinely be cancelled — for a task that is
finishing normally, wait for its completion notification or inspect it with
`TaskOutput` instead of stopping it.

Guidelines:
- This is a general-purpose stop capability for any background task. It is not
  a bash-specific kill.
- Stopping a task is destructive: it may leave partial side effects behind.
  Use it with care.
- If the task has already finished, this tool simply returns its current
  status.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | The background task ID to stop. |
| `reason` | `string` | No | `'Stopped by TaskStop'` | Short reason recorded when the task is stopped. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  task_id: z.string().describe('The background task ID to stop.'),
  reason: z
    .string()
    .default('Stopped by TaskStop')
    .describe('Short reason recorded when the task is stopped.')
    .optional(),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
