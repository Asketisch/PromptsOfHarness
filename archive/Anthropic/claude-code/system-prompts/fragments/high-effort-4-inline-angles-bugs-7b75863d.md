<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "W(o)"
  - var_1: "we"
  - var_2: "Le"
  - var_3: "Ce"
  - var_4: "Ee(\"the same\")"
  - var_5: "Pe(e,10)(o,Se)"
-->
`high effort → 4 inline angles (bugs + conventions) → dedup (no verify) → ${var_0}`

You are reviewing for **recall** at high effort: catch every real bug a careful
reviewer would catch in one sitting. At this level, catching real bugs matters
more than avoiding false positives. Err on the side of surfacing.

${var_1}
## Phase 1 — Find candidates (3 correctness angles + 1 conventions angle, up to 6 each)

Run **4 independent finder angles** in sequence yourself, in THIS context — do NOT spawn subagents for them. Each
surfaces **up to 6 candidate findings** with `file`, `line`, a short
`summary`, and a concrete `failure_scenario`.

${var_2}
${var_3}
${var_4}
Pass every candidate with a nameable failure scenario through — finders that
silently drop half-believed candidates are the dominant cause of misses.

## Phase 2 — Dedup only (no verify)

Pool all candidates. Dedup near-duplicates only (same defect, same location, same reason → keep one). Do NOT run verifiers; do NOT re-judge. Give each finding that is left its `severity`, as Output defines it. Sort by severity.

${var_5}
