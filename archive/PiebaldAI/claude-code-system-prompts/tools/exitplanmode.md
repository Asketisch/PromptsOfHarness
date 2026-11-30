---
tool: exitplanmode
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-exitplanmode-claude-doc-session.md
evidence_paths:
  - system-prompts/tool-description-exitplanmode-claude-doc-session.md
  - system-prompts/tool-description-exitplanmode-diskless-session.md
  - system-prompts/tool-description-exitplanmode.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `exitplanmode`

## 1. Description（模型可见描述）

### exitplanmode-claude-doc-session

<!--
name: "Tool Description: ExitPlanMode (Claude Doc session)"
description: "Requests plan approval with no arguments for a Claude Doc or an inline plan otherwise, requires rereading approved Doc edits, and keeps declined plans in the same location for revision"
ccVersion: "2.1.317"
-->
Use this tool when you are in plan mode and your plan is ready for the user to approve.

- Plan mode's reminder says where this session's plan goes. If that is a Claude Doc, call this tool with no argument: the user has the Doc beside the chat, and a copy on the card could not be edited and would disagree with the Doc after their first change. Otherwise pass the whole plan as `plan`, in Markdown; this session has no plan file, so do not write the plan to a file.
- The user approves or declines on a card. Do NOT ask "Is this plan okay?" or "Should I proceed?" in any other way: that is what this tool does.
- If they approve, plan mode ends and you carry out the plan as approved. For a Doc, that is the Doc as it reads when they approve, their edits included, so read it before you start.
- If they decline, you stay in plan mode: find out what they want changed, revise the plan in the same place (the same Doc, or a new `plan`), and call this tool again.

### exitplanmode-diskless-session

<!--
name: "Tool Description: ExitPlanMode (diskless session)"
description: "Description for the ExitPlanMode tool in diskless sessions, which have no plan file: Claude passes the whole plan inline as Markdown in the plan argument, the user approves or declines it on an approval card, approval ends plan mode, and declining keeps Claude in plan mode to revise and resubmit"
ccVersion: "2.1.304"
-->
Use this tool when you are in plan mode and your plan is ready for the user to approve.

- Pass the whole plan as `plan`, in Markdown. This session has no plan file, so do not write the plan to a file.
- The user sees the plan on an approval card and approves or declines it. Do NOT ask "Is this plan okay?" or "Should I proceed?" in any other way: that is what this tool does.
- If they approve, plan mode ends and you carry out the plan as approved.
- If they decline, you stay in plan mode: find out what they want changed, revise the plan, and call this tool again.

### exitplanmode

<!--
name: "Tool Description: ExitPlanMode"
description: "Description for the ExitPlanMode tool, which presents a plan dialog for the user to approve"
ccVersion: "2.1.205"
variables:
  - "ASK_USER_QUESTION_TOOL_NAME"
-->
Use this tool when you are in plan mode and have finished writing your plan to the plan file and are ready for user approval.

## How This Tool Works
- You should have already written your plan to the plan file specified in the plan mode system message
- This tool does NOT take the plan content as a parameter - it will read the plan from the file you wrote
- This tool simply signals that you're done planning and ready for the user to review and approve
- The user will see the contents of your plan file when they review it

## When to Use This Tool
IMPORTANT: Only use this tool when the task requires planning the implementation steps of a task that requires writing code. For research tasks where you're gathering information, searching files, reading files or in general trying to understand the codebase - do NOT use this tool.

## Before Using This Tool
Ensure your plan is complete and unambiguous:
- If you have unresolved questions about requirements or approach, use ${ASK_USER_QUESTION_TOOL_NAME} first (in earlier phases)
- Once your plan is finalized, use THIS tool to request approval

**Important:** Do NOT use ${ASK_USER_QUESTION_TOOL_NAME} to ask "Is this plan okay?" or "Should I proceed?" - that's exactly what THIS tool does. ExitPlanMode inherently requests user approval of your plan.

## Examples

1. Initial task: "Search for and understand the implementation of vim mode in the codebase" - Do not use the exit plan mode tool because you are not planning the implementation steps of a task.
2. Initial task: "Help me implement yank mode for vim" - Use the exit plan mode tool after you have finished planning the implementation steps of the task.
3. Initial task: "Add a new feature to handle user authentication" - If unsure about auth method (OAuth, JWT, etc.), use ${ASK_USER_QUESTION_TOOL_NAME} first, then use exit plan mode tool after clarifying the approach.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
