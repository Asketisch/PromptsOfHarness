---
tool: wait_for_user_input
harness: qwen-code
source_path: packages/core/src/tools/async-user-question.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `wait_for_user_input`

## 1. Description（模型可见描述）

Wait once for up to 30 seconds only when a required reply to ask_user_question_async is pending and no independent work remains. Do not poll. A timeout never grants approval.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{ type: 'object', properties: {}, additionalProperties: false }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
