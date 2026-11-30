---
tool: tasklist
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-tasklist-teammate-workflow.md
evidence_paths:
  - system-prompts/tool-description-tasklist-teammate-workflow.md
  - system-prompts/tool-description-tasklist.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `tasklist`

## 1. Description（模型可见描述）

### tasklist-teammate-workflow

<!--
name: "Tool Description: TaskList (teammate workflow)"
description: "Conditional section appended to TaskList tool description"
ccVersion: "2.1.38"
-->

## Teammate Workflow

When working as a teammate:
1. After completing your current task, call TaskList to find available work
2. Look for tasks with status 'pending', no owner, and empty blockedBy
3. **Prefer tasks in ID order** (lowest ID first) when multiple tasks are available, as earlier tasks often set up context for later ones
4. Claim an available task using TaskUpdate (set `owner` to your name), or wait for leader assignment
5. If blocked, focus on unblocking tasks or notify the team lead

### tasklist

<!--
name: "Tool Description: TaskList"
description: "Description for the TaskList tool, which lists all tasks in the task list"
ccVersion: "2.1.173"
variables:
  - "TEAMMATE_TASKLIST_WHEN_TO_USE_NOTE"
  - "TASKLIST_ID_OUTPUT_LINE"
  - "TEAMMATE_WORKFLOW_BLOCK"
-->
Use this tool to list all tasks in the task list.

## When to Use This Tool

- To see what tasks are available to work on (status: 'pending', no owner, not blocked)
- To check overall progress on the project
- To find tasks that are blocked and need dependencies resolved
${TEAMMATE_TASKLIST_WHEN_TO_USE_NOTE}- After completing a task, to check for newly unblocked work or claim the next available task
- **Prefer working on tasks in ID order** (lowest ID first) when multiple tasks are available, as earlier tasks often set up context for later ones

## Output

Returns a summary of each task:
${TASKLIST_ID_OUTPUT_LINE}
- **subject**: Brief description of the task
- **status**: 'pending', 'in_progress', or 'completed'
- **owner**: Agent ID if assigned, empty if available
- **blockedBy**: List of open task IDs that must be resolved first (tasks with blockedBy cannot be claimed until dependencies resolve)

Use TaskGet with a specific task ID to view full details including description and comments.
${TEAMMATE_WORKFLOW_BLOCK}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
