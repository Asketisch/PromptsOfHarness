---
tool: ask_user_question
harness: qwen-code
source_path: packages/core/src/tools/askUserQuestion.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `ask_user_question`

## 1. Description（模型可见描述）

Ask the user questions during execution to gather requirements, clarify ambiguity, confirm implementation choices, or offer direction.

Usage notes:
- Users can always select "Other" for custom text input
- Use multiSelect: true when choices are not mutually exclusive
- If recommending an option, place it first with recommended: true (do not append "(Recommended)" to label; the UI localizes it)
- Write questions, headers, option labels, and descriptions in the user's language

Plan mode note: Use this tool to clarify requirements or approaches BEFORE finalizing your plan. Do NOT ask "Is this plan ready?" or "Should I proceed?" — use ExitPlanMode for plan approval.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
