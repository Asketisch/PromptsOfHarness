---
tool: TaskCreate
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

# `TaskCreate`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `TaskCreateInput` / `TaskCreateOutput`.

### cloud-fable-5.1

Use this tool to create a structured task list for your current coding session. This helps you track progress, organize complex tasks, and demonstrate thoroughness to the user.  
It also helps the user understand the progress of the task and overall progress of their requests.

### When to Use This Tool

Use this tool proactively in these scenarios:

- Complex multi-step tasks - When a task requires 3 or more distinct steps or actions
- Non-trivial and complex tasks - Tasks that require careful planning or multiple operations
- Plan mode - When using plan mode, create a task list to track the work
- User explicitly requests todo list - When the user directly asks you to use the todo list
- User provides multiple tasks - When users provide a list of things to be done (numbered or comma-separated)
- After receiving new instructions - Immediately capture user requirements as tasks
- When you start working on a task - Mark it as in_progress BEFORE beginning work
- After completing a task - Mark it as completed and add any new follow-up tasks discovered during implementation

### When NOT to Use This Tool

Skip using this tool when:
- There is only a single, straightforward task
- The task is trivial and tracking it provides no organizational benefit
- The task can be completed in less than 3 trivial steps
- The task is purely conversational or informational

NOTE that you should not use this tool if there is only one trivial task to do. In this case you are better off just doing the task directly.

### Task Fields

- **subject**: A brief, actionable title in imperative form (e.g., "Fix authentication bug in login flow")
- **description**: What needs to be done
- **activeForm** (optional): Present continuous form shown in the spinner when the task is in_progress (e.g., "Fixing authentication bug"). If omitted, the spinner shows the subject instead.

All tasks are created with status `pending`.

### Tips

- Create tasks with clear, specific subjects that describe the outcome
- After creating tasks, use TaskUpdate to set up dependencies (blocks/blockedBy) if needed
- Check TaskList first to avoid creating duplicate tasks

### desktop-fable-5

Use this tool to create a structured task list for your current coding session. This helps you track progress, organize complex tasks, and demonstrate thoroughness to the user.  
It also helps the user understand the progress of the task and overall progress of their requests.

### When to Use This Tool

Use this tool proactively in these scenarios:

- Complex multi-step tasks - When a task requires 3 or more distinct steps or actions
- Non-trivial and complex tasks - Tasks that require careful planning or multiple operations and potentially assigned to teammates
- Plan mode - When using plan mode, create a task list to track the work
- User explicitly requests todo list - When the user directly asks you to use the todo list
- User provides multiple tasks - When users provide a list of things to be done (numbered or comma-separated)
- After receiving new instructions - Immediately capture user requirements as tasks
- When you start working on a task - Mark it as in_progress BEFORE beginning work
- After completing a task - Mark it as completed and add any new follow-up tasks discovered during implementation

### When NOT to Use This Tool

Skip using this tool when:
- There is only a single, straightforward task
- The task is trivial and tracking it provides no organizational benefit
- The task can be completed in less than 3 trivial steps
- The task is purely conversational or informational

NOTE that you should not use this tool if there is only one trivial task to do. In this case you are better off just doing the task directly.

### Task Fields

- **subject**: A brief, actionable title in imperative form (e.g., "Fix authentication bug in login flow")
- **description**: What needs to be done
- **activeForm** (optional): Present continuous form shown in the spinner when the task is in_progress (e.g., "Fixing authentication bug"). If omitted, the spinner shows the subject instead.

All tasks are created with status `pending`.

### Tips

- Create tasks with clear, specific subjects that describe the outcome
- After creating tasks, use TaskUpdate to set up dependencies (blocks/blockedBy) if needed
- Include enough detail in the description for another agent to understand and complete the task
- New tasks are created with status 'pending' and no owner - use TaskUpdate with the `owner` parameter to assign them
- Check TaskList first to avoid creating duplicate tasks

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `subject` | `string` | Yes | `-` | A brief title for the task |
| `description` | `string` | Yes | `-` | What needs to be done |
| `activeForm` | `string` | No | `-` | Present continuous form shown in spinner when in_progress (e.g., "Running tests") |
| `metadata` | `{ [k: string]: unknown; }` | No | `-` | Arbitrary metadata to attach to the task |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface TaskCreateInput {
  /**
   * A brief title for the task
   */
  subject: string;
  /**
   * What needs to be done
   */
  description: string;
  /**
   * Present continuous form shown in spinner when in_progress (e.g., "Running tests")
   */
  activeForm?: string;
  /**
   * Arbitrary metadata to attach to the task
   */
  metadata?: {
    [k: string]: unknown;
  };
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `TaskCreateOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `task` (`{ id: string; subject: string; /** * The task's description as saved. It can differ fro...`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface TaskCreateOutput {
  task: {
    id: string;
    subject: string;
    /**
     * The task's description as saved. It can differ from the tool_use input if Claude Code corrects a malformed call or a PreToolUse hook changes the input. Absent in results from older Claude Code versions.
     */
    description?: string;
  };
}
```

</details>
