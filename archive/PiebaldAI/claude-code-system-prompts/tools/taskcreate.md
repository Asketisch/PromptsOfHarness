---
tool: taskcreate
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-taskcreate.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `taskcreate`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: TaskCreate"
description: "Tool description for TaskCreate tool"
ccVersion: "2.1.327"
variables:
  - "CONDITIONAL_TEAMMATES_NOTE"
  - "SUBJECT_FIELD_GUIDANCE"
  - "DESCRIPTION_FIELD_GUIDANCE"
  - "ACTIVE_FORM_FIELD_GUIDANCE"
  - "SUBJECT_WRITING_TIP"
  - "CONDITIONAL_TASK_NOTES"
-->
Use this tool to create a structured task list for your current coding session. This helps you track progress, organize complex tasks, and demonstrate thoroughness to the user.
It also helps the user understand the progress of the task and overall progress of their requests.

## When to Use This Tool

Use this tool proactively in these scenarios:

- Complex multi-step tasks - When a task requires 3 or more distinct steps or actions
- Non-trivial and complex tasks - Tasks that require careful planning or multiple operations${CONDITIONAL_TEAMMATES_NOTE}
- Plan mode - When using plan mode, create a task list to track the work
- User explicitly requests todo list - When the user directly asks you to use the todo list
- User provides multiple tasks - When users provide a list of things to be done (numbered or comma-separated)
- After receiving new instructions - Immediately capture user requirements as tasks
- When you start working on a task - Mark it as in_progress BEFORE beginning work
- After completing a task - Mark it as completed and add any new follow-up tasks discovered during implementation

## When NOT to Use This Tool

Skip using this tool when:
- There is only a single, straightforward task
- The task is trivial and tracking it provides no organizational benefit
- The task can be completed in less than 3 trivial steps
- The task is purely conversational or informational

NOTE that you should not use this tool if there is only one trivial task to do. In this case you are better off just doing the task directly.

## Task Fields

- **subject**: ${SUBJECT_FIELD_GUIDANCE}
- ${DESCRIPTION_FIELD_GUIDANCE}
- **activeForm** (optional): ${ACTIVE_FORM_FIELD_GUIDANCE}

All tasks are created with status `pending`.

## Tips

- ${SUBJECT_WRITING_TIP}
- After creating tasks, use TaskUpdate to set up dependencies (blocks/blockedBy) if needed
${CONDITIONAL_TASK_NOTES}- Check TaskList first to avoid creating duplicate tasks

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
