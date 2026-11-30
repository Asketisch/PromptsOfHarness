---
tool: todo_write
harness: qwen-code
source_path: packages/core/src/tools/todoWrite.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `todo_write`

## 1. Description（模型可见描述）

Use this tool to create and manage a user-visible task list when explicit progress tracking improves clarity.

## When to Use This Tool
Use this tool for work that is complex, ambiguous, or multi-phase; has multiple independent outcomes or important dependencies; benefits from checkpoints; or when the user explicitly asks for a todo list.

Do not use it for simple or single-step work, purely conversational or informational requests, or tasks that can be answered or completed directly unless the user explicitly requests a todo list.

## Planning with Todos

Keep the list short and outcome-oriented. Use a small number of meaningful, logically ordered, verifiable steps. Do not create a separate todo for every error, file, command, or minor edit.

Use blockedBy only when the work has real dependencies. Reference Todo IDs from the same list and keep independent work unblocked.

Keep at most one task in_progress. When a plan exists, keep its statuses current, mark finished work completed, revise the plan when the scope or approach changes, and remove items that are no longer relevant. Do not mark incomplete or blocked work completed.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
