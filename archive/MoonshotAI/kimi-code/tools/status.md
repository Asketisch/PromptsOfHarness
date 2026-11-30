---
tool: status
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/status/status.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/status/status.md
  - packages/agent-core-v2/src/features/tower/tools/status/status.ts
  - packages/agent-core-v2/src/features/tower/tools/status/statusReader.ts
  - packages/agent-core-v2/src/features/tower/tools/status/statusTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `status`

## 1. Description（模型可见描述）

Show the tower dashboard: missions (kind/status/owner), the agent roster, and each unmerged mission's structured merge-gate state (ready/blocks with reason codes), your inbox message count, and the last activity log lines. Missions, roster, merge-gate, awaiting-spawn, and death-warning lists each return at most limit entries (default 20), newest first; full totals and omission counts remain visible, so increase limit when older details are needed. Worker runtime that cannot be observed authoritatively is shown as unknown, not idle. Planned missions without a worker are called out in Awaiting spawn. If .tower/comms/state.json was deleted while .tower/ survives, this returns a state-lost report (and a recovered state is flagged with its recoveredAt marker) instead of failing — report the history loss to the user when you see either.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `string` | No | `-` | Maximum entries to return in each detail list (default 20), newest first |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    limit: z
      .number()
      .int()
      .positive()
      .optional()
      .describe('Maximum entries to return in each detail list (default 20), newest first'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
