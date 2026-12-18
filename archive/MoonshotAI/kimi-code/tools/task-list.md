---
tool: task-list
harness: kimi-code
source_path: packages/agent-core-v2/src/features/task/tools/task-list/task-list.md
evidence_paths:
  - packages/agent-core-v2/src/features/task/tools/task-list/task-list.md
  - packages/agent-core-v2/src/features/task/tools/task-list/task-list.ts
  - packages/agent-core-v2/src/features/task/tools/task-list/taskListTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `task-list`

## 1. Description（模型可见描述）

List background tasks and their current status, including task IDs for `TaskOutput`.

After context compaction, or whenever unsure which tasks are running, call TaskList instead of guessing IDs. With `active_only=false`, `lost` tasks from previous processes may appear; treat them as terminated.

This tool is read-only and safe in plan mode; it does not return task output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `active_only` | `string` | No | `true` | Whether to list only non-terminal background tasks. |
| `limit` | `string` | No | `20` | Maximum number of tasks to return. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  active_only: z
    .boolean()
    .optional()
    .default(true)
    .describe('Whether to list only non-terminal background tasks.'),
  limit: z
    .number()
    .int()
    .min(1)
    .max(100)
    .default(20)
    .describe('Maximum number of tasks to return.')
    .optional(),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
