---
tool: cron-delete
harness: kimi-code
source_path: packages/agent-core-v2/src/features/cron/tools/cron-delete/cron-delete.md
evidence_paths:
  - packages/agent-core-v2/src/features/cron/tools/cron-delete/cron-delete.md
  - packages/agent-core-v2/src/features/cron/tools/cron-delete/cron-delete.ts
  - packages/agent-core-v2/src/features/cron/tools/cron-delete/cronDeleteTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `cron-delete`

## 1. Description（模型可见描述）

Cancel a live cron task by its `id`. Fired one-shots and expired tasks are already gone; if an id is not found, call CronList instead of retrying it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | The cron job id (ULID) returned by CronCreate / CronList. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  id: z
    .string()
    .describe('The cron job id (ULID) returned by CronCreate / CronList.'),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
