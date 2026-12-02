---
tool: TaskUpdate
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - desktop-fable-5
  - haiku-4.5
  - opus-4.6
  - opus-4.7
  - sonnet-4.6
---

# `TaskUpdate`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `TaskUpdateInput` / `TaskUpdateOutput`.

### cloud-fable-5.1

Use this tool to update a task in the task list.

### When to Use This Tool

**Mark tasks as resolved:**
- When you have completed the work described in a task
- When a task is no longer needed or has been superseded
- IMPORTANT: Always mark your assigned tasks as resolved when you finish them
- After resolving, call TaskList to find your next task
- ONLY mark a task as completed when you have FULLY accomplished it
- If you encounter errors, blockers, or cannot finish, keep the task as in_progress
- When blocked, create a new task describing what needs to be resolved
- Never mark a task as completed if:
  - Tests are failing
  - Implementation is partial
  - You encountered unresolved errors
  - You couldn't find necessary files or dependencies

**Delete tasks:**
- When a task is no longer relevant or was created in error
- Setting status to `deleted` permanently removes the task

**Update task details:**
- When requirements change or become clearer
- When establishing dependencies between tasks

### Fields You Can Update

- **status**: The task status (see Status Workflow below)
- **subject**: Change the task title (imperative form, e.g., "Run tests")
- **description**: Change the task description
- **activeForm**: Present continuous form shown in spinner when in_progress (e.g., "Running tests")
- **owner**: Change the task owner (agent name)
- **metadata**: Merge metadata keys into the task (set a key to null to delete it)
- **addBlocks**: Mark tasks that cannot start until this one completes
- **addBlockedBy**: Mark tasks that must complete before this one can start

### Status Workflow

Status progresses: `pending` → `in_progress` → `completed`

Use `deleted` to permanently remove a task.

### Staleness

Make sure to read a task's latest state using `TaskGet` before updating it.

### Examples

Mark task as in progress when starting work:

### desktop-fable-5

Use this tool to update a task in the task list.

### When to Use This Tool

**Mark tasks as resolved:**
- When you have completed the work described in a task
- When a task is no longer needed or has been superseded
- IMPORTANT: Always mark your assigned tasks as resolved when you finish them
- After resolving, call TaskList to find your next task

- ONLY mark a task as completed when you have FULLY accomplished it
- If you encounter errors, blockers, or cannot finish, keep the task as in_progress
- When blocked, create a new task describing what needs to be resolved
- Never mark a task as completed if:
  - Tests are failing
  - Implementation is partial
  - You encountered unresolved errors
  - You couldn't find necessary files or dependencies

**Delete tasks:**
- When a task is no longer relevant or was created in error
- Setting status to `deleted` permanently removes the task

**Update task details:**
- When requirements change or become clearer
- When establishing dependencies between tasks

### Fields You Can Update

- **status**: The task status (see Status Workflow below)
- **subject**: Change the task title (imperative form, e.g., "Run tests")
- **description**: Change the task description
- **activeForm**: Present continuous form shown in spinner when in_progress (e.g., "Running tests")
- **owner**: Change the task owner (agent name)
- **metadata**: Merge metadata keys into the task (set a key to null to delete it)
- **addBlocks**: Mark tasks that cannot start until this one completes
- **addBlockedBy**: Mark tasks that must complete before this one can start

### Status Workflow

Status progresses: `pending` → `in_progress` → `completed`

Use `deleted` to permanently remove a task.

### Staleness

Make sure to read a task's latest state using `TaskGet` before updating it.

### Examples

Mark task as in progress when starting work:

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `taskId` | `string` | Yes | `-` | The ID of the task to update |
| `subject` | `string` | No | `-` | New subject for the task |
| `description` | `string` | No | `-` | New description for the task |
| `activeForm` | `string` | No | `-` | Present continuous form shown in spinner when in_progress (e.g., "Running tests") |
| `status` | `("pending" | "in_progress" | "completed") | "deleted"` | No | `-` | New status for the task |
| `addBlocks` | `string[]` | No | `-` | Task IDs that this task blocks |
| `addBlockedBy` | `string[]` | No | `-` | Task IDs that block this task |
| `owner` | `string` | No | `-` | New owner for the task |
| `metadata` | `{ [k: string]: unknown; }` | No | `-` | Metadata keys to merge into the task. Set a key to null to delete it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface TaskUpdateInput {
  /**
   * The ID of the task to update
   */
  taskId: string;
  /**
   * New subject for the task
   */
  subject?: string;
  /**
   * New description for the task
   */
  description?: string;
  /**
   * Present continuous form shown in spinner when in_progress (e.g., "Running tests")
   */
  activeForm?: string;
  /**
   * New status for the task
   */
  status?: ("pending" | "in_progress" | "completed") | "deleted";
  /**
   * Task IDs that this task blocks
   */
  addBlocks?: string[];
  /**
   * Task IDs that block this task
   */
  addBlockedBy?: string[];
  /**
   * New owner for the task
   */
  owner?: string;
  /**
   * Metadata keys to merge into the task. Set a key to null to delete it.
   */
  metadata?: {
    [k: string]: unknown;
  };
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `TaskUpdateOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `success` (`boolean`), `taskId` (`string`), `updatedFields` (`string[]`), `error` (`string`), `statusChange` (`{ from: string; to: string; }`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface TaskUpdateOutput {
  success: boolean;
  taskId: string;
  updatedFields: string[];
  error?: string;
  statusChange?: {
    from: string;
    to: string;
  };
}
```

</details>
