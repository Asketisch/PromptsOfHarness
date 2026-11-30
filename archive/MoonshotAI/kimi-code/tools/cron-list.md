---
tool: cron-list
harness: kimi-code
source_path: packages/agent-core-v2/src/features/cron/tools/cron-list/cron-list.md
evidence_paths:
  - packages/agent-core-v2/src/features/cron/tools/cron-list/cron-list.md
  - packages/agent-core-v2/src/features/cron/tools/cron-list/cron-list.ts
  - packages/agent-core-v2/src/features/cron/tools/cron-list/cronListTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `cron-list`

## 1. Description（模型可见描述）

List this session's cron tasks. Read-only. `stale: true` marks a recurring task whose next fire is its last. After a context compaction, call this instead of guessing ids.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
