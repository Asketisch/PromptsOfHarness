---
tool: mission
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/mission/mission.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/mission/mission.md
  - packages/agent-core-v2/src/features/tower/tools/mission/mission.ts
  - packages/agent-core-v2/src/features/tower/tools/mission/missionTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `mission`

## 1. Description（模型可见描述）

Read or update a tower mission.

With only an id, returns the mission view (status, tasks, blockers, notes). With patch fields, applies them: workers may only update the mission they own — the store rejects anything else. Use task_done to tick checklist items, task_drop (with task_drop_reason) to drop a legitimately descoped task — the reason is recorded in the mission notes and the activity log — note to log decisions, blocker when stuck (the tower watches for blocked missions).

Status lifecycle: planned → active → completed → merged. "completed" means awaiting review for a build mission or artifact acceptance for an artifact mission, not done — the branch can still be sent back for rework: when a review with a non-clean verdict lands on the mission's branch, the store flips a completed mission back to active automatically (merged never flips; planned, blocked, and paused are left alone). Neither workers nor the tower can set status=merged through this tool: only TowerMerge records merged after its merge gate succeeds. Merged and abandoned are both terminal, so a generic patch cannot reopen either one. The store refuses the transition to completed while the mission has blockers or still has open (neither done nor dropped) tasks — the error identifies them — and, for build and artifact missions, while the mission branch has no committed diff vs its base. A survey mission may complete without a branch, but an existing survey branch must be zero-diff. A roster agent's own transition to completed is also refused while its inbox holds messages it has not read yet — the error names the unread count; read every unread page with TowerInbox and incorporate anything new into the delivery first (the tower is exempt from this check). For an artifact mission, finish with TowerComplete rather than a generic status=completed patch — only TowerComplete records the completion tip and key artifacts that acceptance is bound to.

Tower only: status=abandoned gives a mission up without merging — its scope stops reserving files for TowerPlan, its dependents may merge, and its branch drops out of conflict checks. Use it for stale missions carried over from a previous session, or for work that will not land; abandoned missions stay in MISSIONS.md (🚫) as the audit trail and cannot be reopened.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Mission id (e.g. "M1") |
| `status` | `string` | No | `-` |  |
| `note` | `string` | No | `-` | Append a decision-log note |
| `blocker` | `string` | No | `-` | Report a blocker (also sets status to blocked) |
| `clear_blockers` | `boolean` | No | `-` | Clear all recorded blockers |
| `task_done` | `string` | No | `-` | Mark the first open task containing this text as done |
| `task_drop` | `string` | No | `-` |  |
| `task_drop_reason` | `string` | No | `-` | Mandatory with task_drop: why the task is legitimately descoped |
| `scope` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    id: z.string().describe('Mission id (e.g. "M1")'),
    status: z
      .enum(['planned', 'active', 'completed', 'blocked', 'paused', 'merged', 'abandoned'])
      .optional()
      .describe(
        'New lifecycle status. Workers may update only their own mission. "abandoned" is tower-only and gives the mission up without merging. "merged" cannot be set here; only TowerMerge records it after the merge gate succeeds. Merged and abandoned are terminal and cannot be reopened by a generic patch.',
      ),
    note: z.string().optional().describe('Append a decision-log note'),
    blocker: z.string().optional().describe('Report a blocker (also sets status to blocked)'),
    clear_blockers: z.boolean().optional().describe('Clear all recorded blockers'),
    task_done: z
      .string()
      .optional()
      .describe('Mark the first open task containing this text as done'),
    task_drop: z
      .string()
      .optional()
      .describe(
        'Mark the first open task containing this text as dropped — the escape hatch for legitimately descoped tasks; requires task_drop_reason and is recorded in the mission notes and the activity log',
      ),
    task_drop_reason: z
      .string()
      .optional()
      .describe('Mandatory with task_drop: why the task is legitimately descoped'),
    scope: z
      .array(z.string())
      .optional()
      .describe(
        'Tower only: replace the mission scope globs (picomatch — `**` crosses directories). Logged; widens what the merge gate accepts.',
      ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
