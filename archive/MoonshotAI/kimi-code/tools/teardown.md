---
tool: teardown
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/teardown/teardown.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/teardown/teardown.md
  - packages/agent-core-v2/src/features/tower/tools/teardown/teardown.ts
  - packages/agent-core-v2/src/features/tower/tools/teardown/teardownTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `teardown`

## 1. Description（模型可见描述）

Tear down the tower workspace after all missions are merged (or abandoned).

Removes the mission worktrees and reports one line per worktree. A worktree is kept, with the reason in the report, when:

- its roster agent still has a running task in this session (`live agent: <name>`) — this protection cannot be overridden, not even with force;
- it is named in exclude (`excluded`);
- it contains uncommitted changes (`uncommitted changes`) — removed only when force is set.

Worktrees git no longer knows are reported as already removed. Set dry_run to preview the exact remove/keep decisions with their reasons before committing to them; a dry run changes nothing on disk or in state.

Tower mode stays active after teardown: the next objective starts with TowerInit, and the human turns the mode off explicitly with /tower off. The .tower/comms/ directory (state, inbox, findings, reviews, activity log) is always kept as the audit trail.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `force` | `string` | No | `-` |  |
| `exclude` | `string` | No | `-` |  |
| `dry_run` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    force: z
      .boolean()
      .optional()
      .describe(
        'Remove worktrees even when they contain uncommitted changes — a worktree whose roster agent is still running is kept regardless',
      ),
    exclude: z
      .array(z.string())
      .optional()
      .describe(
        'Worktree names to keep — they are skipped and reported, whatever their state',
      ),
    dry_run: z
      .boolean()
      .optional()
      .describe(
        'Print the would-remove / would-keep list with reasons without changing anything on disk or in state',
      ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
