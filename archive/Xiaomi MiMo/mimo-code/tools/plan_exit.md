---
tool: plan_exit
harness: mimo-code
source_path: packages/cli/src/tool/plan.ts
evidence_paths:
  - packages/cli/src/tool/plan.ts
  - packages/cli/src/tool/plan-exit.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `plan_exit`

## 1. Description（模型可见描述）

Request to exit plan mode and switch to build agent for implementation.

This tool is always present regardless of current mode. It is only effective in plan mode — calling it from any other mode will return an error.

Call this tool:
- After you have written a complete plan to the plan file
- After you have clarified any questions with the user
- When you are confident the plan is ready for implementation

Do NOT call this tool:
- If you are not currently in plan mode
- Before you have created or finalized the plan
- If you still have unanswered questions about the implementation
- If the user has indicated they want to continue planning

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
