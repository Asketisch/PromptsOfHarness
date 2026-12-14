---
tool: TaskList
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - haiku-4.5
  - opus-4.6
  - opus-4.7
  - sonnet-4.6
---

# `TaskList`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `TaskListInput` / `TaskListOutput`.

### cloud-fable-5.2

Use this tool to list all tasks in the task list.

### When to Use This Tool

- To see what tasks are available to work on (status: 'pending', no owner, not blocked)
- To check overall progress on the project
- To find tasks that are blocked and need dependencies resolved
- After completing a task, to check for newly unblocked work or claim the next available task
- **Prefer working on tasks in ID order** (lowest ID first) when multiple tasks are available, as earlier tasks often set up context for later ones

### Output

Returns a summary of each task:
- **id**: Task identifier (use with TaskGet, TaskUpdate)
- **subject**: Brief description of the task
- **status**: 'pending', 'in_progress', or 'completed'
- **owner**: Agent ID if assigned, empty if available
- **blockedBy**: List of open task IDs that must be resolved first (tasks with blockedBy cannot be claimed until dependencies resolve)

Use TaskGet with a specific task ID to view full details including description and comments.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface TaskListInput {}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `TaskListOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `tasks` (`{ id: string; subject: string; status: "pending" | "in_progress" | "completed"; owner?:...`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface TaskListOutput {
  tasks: {
    id: string;
    subject: string;
    status: "pending" | "in_progress" | "completed";
    owner?: string;
    blockedBy: string[];
  }[];
}
```

</details>
