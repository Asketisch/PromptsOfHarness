---
tool: get_goal
harness: minimax-code
source_path: packages/agent-modules/goal/src/tool-defs.ts
schema_origin: typebox
output_contract: tool-result-with-metadata
---

# `get_goal`

## 1. Description（模型可见描述）

Get the current goal for this thread, including status, timestamps, token usage, and token budget.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `{ content, details }` structured goal result.
