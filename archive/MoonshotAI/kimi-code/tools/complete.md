---
tool: complete
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/complete/complete.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/complete/complete.md
  - packages/agent-core-v2/src/features/tower/tools/complete/complete.ts
  - packages/agent-core-v2/src/features/tower/tools/complete/completeTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `complete`

## 1. Description（模型可见描述）

Complete the mission owned by the calling tower worker and persist its standard completion notification in one locked protocol flow. The tower and reviewers cannot use this tool.

`report` is required and must contain non-whitespace text. For a build mission, write the full implementation report, reconciled against every mission task; the tool records `completed` and stores a `review-request` to the tower. For a survey mission, report the complete investigation result; the tool records `completed` and stores `survey-summary` instead. For an artifact mission, reconcile every task in `report` and pass `key_artifacts` with the committed paths of the key deliverables the human should inspect. Each key path must belong to the committed branch diff, exist as a file at the completion tip, and stay inside the mission scope, but the key paths do not need to cover the whole diff. The tool stores an `acceptance-request` with those key artifacts and the number of additional committed files, all bound to the exact branch tip; the tower can inspect the current full manifest on request. Approval authorizes the entire tip, not only the key artifacts. If anything is committed after that, run TowerComplete again with the updated report and `key_artifacts` before requesting acceptance.

Completion checks are part of the same flow: no open tasks or blockers, every unread inbox page read, a committed build or artifact diff, and a zero-diff survey branch. A failed check writes no notification. If notification storage fails after the mission was persisted, the result says so explicitly. Retrying with the same report and, for artifact missions, the same `key_artifacts` at the same tip reuses an already stored notification instead of silently writing a duplicate.

If the tower state was lost (.tower/comms deleted while .tower/ survives), the mission record is gone, so no mission is marked completed: the tool recovers a minimal state stamped recoveredAt, delivers the report to the tower as a degraded completion message, and says so explicitly in the result.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `report` | `string` | Yes | `-` | Full completion report for the tower and the next review round |
| `key_artifacts` | `string` | No | `-` | Required for artifact missions: committed paths of the key deliverables for acceptance. Approval covers the entire completion tip, not only these paths |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    report: z
      .string()
      .refine((value) => value.trim().length > 0, { message: 'report must not be empty' })
      .describe('Full completion report for the tower and the next review round'),
    key_artifacts: z
      .array(z.string())
      .optional()
      .describe('Required for artifact missions: committed paths of the key deliverables for acceptance. Approval covers the entire completion tip, not only these paths'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
