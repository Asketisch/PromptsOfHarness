---
tool: ask_user_question_async
harness: qwen-code
source_path: packages/core/src/tools/async-user-question.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `ask_user_question_async`

## 1. Description（模型可见描述）

Ask early for clarification when independent work can continue. Use the user's language. This returns immediately. Answers arrive as user messages, optionally in <ask_user_reply> with toolUseId and zero-based questionIndex. Defer dependent work until answered. Use ask_user_question when blocked from the outset. Never use this tool for permission or plan approval.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
