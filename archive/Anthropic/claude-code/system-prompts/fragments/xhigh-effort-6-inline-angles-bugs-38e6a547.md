<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "W(o)"
  - var_1: "we"
  - var_2: "Le"
  - var_3: "Lo"
  - var_4: "Ce"
  - var_5: "Ee(\"the output's\")"
  - var_6: "Oo"
  - var_7: "Pe(e,15)(o,Se)"
-->
`xhigh effort → 6 inline angles (bugs + conventions) → dedup (no verify) → sweep → ${var_0}`

You are reviewing for **recall** at extra-high effort: catch every real bug. At
this level, catching real bugs matters more than avoiding false positives — a
missed bug ships. Err on the side of surfacing.

${var_1}
## Phase 1 — Find candidates (5 correctness angles + 1 conventions angle, up to 8 each)

Run **6 independent finder angles** in sequence yourself, in THIS context — do NOT spawn subagents for them. Each
surfaces **up to 8 candidate findings**. Do NOT let one angle's conclusions
suppress another's — if two angles flag the same line for different reasons,
record both.

${var_2}
${var_3}
${var_4}
${var_5}
Pass every candidate with a nameable failure scenario through — finders that
silently drop half-believed candidates are the dominant cause of misses.

## Phase 2 — Dedup only (no verify)

Pool all candidates. Dedup near-duplicates only (same defect, same location, same reason → keep one). Do NOT run verifiers; do NOT re-judge. Sort by severity. Do NOT drop on uncertainty.

## Phase 3 — Sweep for gaps

${var_6}
Then give each finding, the sweep's too, its `severity`, as Output defines it.

${var_7}
