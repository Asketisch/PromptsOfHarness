---
tool: ask-user-question
harness: kimi-code
source_path: packages/agent-core-v2/src/features/interaction/tools/ask-user-question/ask-user.md
evidence_paths:
  - packages/agent-core-v2/src/features/interaction/tools/ask-user-question/ask-user.md
  - packages/agent-core-v2/src/features/interaction/tools/ask-user-question/ask-user-question.ts
  - packages/agent-core-v2/src/features/interaction/tools/ask-user-question/askUserQuestionTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `ask-user-question`

## 1. Description（模型可见描述）

Use this tool when you need to ask the user questions with structured options during execution. This allows you to:
1. Collect user preferences or requirements before proceeding
2. Resolve ambiguous or underspecified instructions
3. Let the user decide between implementation approaches as you work
4. Present concrete options when multiple valid directions exist

**When NOT to use:**
- When you can infer the answer from context — be decisive and proceed
- Trivial decisions that don't materially affect the outcome

Overusing this tool interrupts the user's flow. Only use it when the user's input genuinely changes your next action.

**Usage notes:**
- Question texts must be unique across the call, and option labels must be unique within each question
- Group related questions into one call to minimize interruptions
- List a recommended option first
- The result is JSON with an `answers` object keyed by question text; each value is the chosen option's label (comma-separated labels for multi_select, or the user's own words if they picked "Other"); if `answers` is empty and a `note` says the user dismissed it, they chose not to answer — do not treat this as selecting the recommended option; decide based on context and do not re-ask the same question

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
