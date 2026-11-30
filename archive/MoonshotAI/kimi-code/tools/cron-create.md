---
tool: cron-create
harness: kimi-code
source_path: packages/agent-core-v2/src/features/cron/tools/cron-create/cron-create.md
evidence_paths:
  - packages/agent-core-v2/src/features/cron/tools/cron-create/cron-create.md
  - packages/agent-core-v2/src/features/cron/tools/cron-create/cron-create.ts
  - packages/agent-core-v2/src/features/cron/tools/cron-create/cronCreateTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `cron-create`

## 1. Description（模型可见描述）

Schedule a prompt to be enqueued later in this session, recurring or once.

When the requested time is approximate, avoid minute 0 and 30 so fires from many users do not land at once: "around 9" → `57 8 * * *`, "hourly" → `7 * * * *`.

Tasks fire only while this session is alive and idle, and never carry over to a new session. Missed fires collapse into one delivery with `coalescedCount` > 1: act on the latest state once. The final fire carries `stale="true"`, so call CronCreate again with the same `cron` and `prompt` if the schedule is still wanted.

Users cannot manage cron tasks themselves: after creating one, tell the user its `id` and that they can ask you to cancel or change it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cron` | `string` | Yes | `-` |  |
| `prompt` | `string` | Yes | `-` | The prompt to enqueue at each fire time. Limited to 8 KiB (UTF-8). |
| `recurring` | `string` | No | `true` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  cron: z
    .string()
    .describe(
      '5-field cron expression in local time: "M H DoM Mon DoW" (e.g. "*/5 * * * *" = every 5 minutes; "30 14 28 2 *" = Feb 28 at 2:30pm local — a pinned date like this repeats yearly unless you also pass recurring: false).',
    ),
  prompt: z
    .string()
    .min(1)
    .max(MAX_PROMPT_BYTES)
    .describe('The prompt to enqueue at each fire time. Limited to 8 KiB (UTF-8).'),
  recurring: z
    .boolean()
    .optional()
    .default(true)
    .describe(
      'true (default) = fire on every cron match until deleted or auto-expired after 7 days. false = fire once at the next match, then auto-delete. Use false for "remind me at X" one-shot requests with pinned minute/hour/dom/month.',
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
