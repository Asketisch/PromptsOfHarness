---
tool: plan
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/plan/plan.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/plan/plan.md
  - packages/agent-core-v2/src/features/tower/tools/plan/plan.ts
  - packages/agent-core-v2/src/features/tower/tools/plan/planTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `plan`

## 1. Description（模型可见描述）

Split the tower goal into missions. Each mission gets an id (M1, M2, …), a branch (feat/<slug>), and an isolated git worktree (.tower/worktrees/wt-N).

Write tasks as verifiable check items — the worker ticks them off, the completion report reconciles against them item by item, and the reviewer maps every one to the diff. When the user's own words carry intent your paraphrase could lose, copy the key sentences into `context` verbatim (when in doubt, include it): context supplements your paraphrase, never replaces it, and travels with the mission into the worker and reviewer briefings. Do not paste the full conversation history into it.

Use `kind: "build"` for independently reviewed code changes, `kind: "survey"` for read-only investigation, and `kind: "artifact"` for committed deliverables such as rendered results, training outputs, or analysis reports. Artifact missions need tower-recorded acceptance of the entire committed tip rather than independent review; survey missions close zero-diff without review or a real merge.

Rules enforced by the store: scopes of build and artifact missions must be pairwise disjoint or serialized by a dependency — for overlapping build or artifact scopes, the store auto-adds merge dependencies from later missions to earlier ones; workers still spawn and edit in parallel; survey missions are read-only and reserve no scope; deps must reference existing mission ids; and mission branches must be unique — a title whose slugged branch collides with any existing mission's branch (including abandoned or merged ones) or with an unowned local git branch is rejected, so rename the title and plan again. Titles must be printable ASCII English with a unique identifier word (e.g. a business code like B010100); any non-ASCII character is rejected outright. Plan once, then spawn one worker per mission with TowerSpawn.

Scope globs do not capture semantic dependencies; add explicit deps when a mission requires another mission to merge first.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `missions` | `string` | No | `-` | Mission ids (e.g. "M1") that must merge before this one can merge |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    missions: z
      .array(
        z
          .object({
            title: z
              .string()
              .describe(
                'Short mission title; becomes the branch/worktree slug. Printable ASCII English only — any non-ASCII character is rejected. Include a unique identifier word (a business code, a module name, a ticket id).',
              ),
            scope: z
              .array(z.string())
              .min(1)
              .describe(
                'Files/globs this mission may touch (e.g. "src/build/**"). Scopes of different build and artifact missions should be disjoint; when they overlap, the store auto-adds a dependency that serializes their merges.',
              ),
            tasks: z
              .array(z.string())
              .optional()
              .describe(
                'Checklist the worker will tick off via TowerMission task_done — write each task as a verifiable item',
              ),
            context: z
              .string()
              .optional()
              .describe(
                "The user's own key sentences about this mission, copied verbatim — the tower's paraphrase supplements them, never replaces them. Fill this whenever the requirement could be misread; never paste the full conversation history.",
              ),
            deps: z
              .array(z.string())
              .optional()
              .describe('Mission ids (e.g. "M1") that must merge before this one can merge'),
            kind: z
              .enum(['build', 'survey', 'artifact'])
              .optional()
              .describe(
                '"survey" = read-only, zero-diff investigation with no reserved scope or review. "artifact" = committed deliverables with reserved scope and tower-recorded acceptance of the entire committed tip instead of independent review. Default "build".',
              ),
          })
          .strict(),
      )
      .min(1),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
