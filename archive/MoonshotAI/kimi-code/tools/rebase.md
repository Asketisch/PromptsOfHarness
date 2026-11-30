---
tool: rebase
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/rebase/rebase.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/rebase/rebase.md
  - packages/agent-core-v2/src/features/tower/tools/rebase/rebase.ts
  - packages/agent-core-v2/src/features/tower/tools/rebase/rebaseTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `rebase`

## 1. Description（模型可见描述）

Rebase a mission branch onto the current base branch, inside the mission's own worktree.

The tower uses this when `TowerMerge` refuses with `stale-base` (the base moved after the branch spawned) or after a merge reports branches that now conflict with the base. The rebase runs in the mission worktree on the base branch's latest commit:

- Refuses while the mission's worker is mid-turn or the worktree has uncommitted changes — rebasing under a running worker could race its edits.
- Clean rebase of a build mission → the branch tip moves; the old review keeps its exact-tip binding, but merge approval still requires a clean review with merge recommendation "merge" (never `hold` or `fix-then-merge`).
- Clean rebase of an artifact mission → the old acceptance stays tied to the pre-rebase commit; the worker must run TowerComplete again at the rebased tip, and fresh acceptance is required before merging.
- Conflict → only a rebase left in progress with actual unmerged paths is classified as a conflict: it is aborted with recovery postconditions checked, the files are reported, and the mission is marked blocked for the worker. Other errors are not mislabeled as conflicts; failed abort or recovery is reported as recovery-required.

Only the tower runs this tool; a worker rebases only when the tower asks it to.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `mission` | `string` | Yes | `-` | Mission id (e.g. "M3") whose branch should be rebased onto the current base |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    mission: z
      .string()
      .describe('Mission id (e.g. "M3") whose branch should be rebased onto the current base'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
