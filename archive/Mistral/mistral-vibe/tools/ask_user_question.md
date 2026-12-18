---
tool: ask_user_question
harness: mistral-vibe
source_path: vibe/core/tools/builtins/ask_user_question.py
evidence_paths:
  - vibe/core/tools/builtins/ask_user_question.py
  - vibe/core/tools/builtins/prompts/ask_user_question.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `ask_user_question`

## 1. Description（模型可见描述）

Ask the user questions with structured options and wait for their answers. Put every blocking decision in this call, one question per decision. A decision is blocking when only the user can settle it (not the request, the code, or the project's conventions) and its answer changes what you do next; settle the rest yourself.

The user may not have read your tool output, so make each item self-contained: write a short, direct question in `question` naming the subject, and put supporting background (status, findings, links, why you ask) in `context` rather than cramming it into `question` or referring to "these three" or "the above". After tool calls, first say in a sentence or two what you found, then ask.

When you have a clear recommendation, put that option first and set `recommended: true` on it instead of writing "(Recommended)" in the label or description. Leave `recommended` unset when no option is clearly better.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`AskUserQuestionResult`。

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/ask_user_question.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
