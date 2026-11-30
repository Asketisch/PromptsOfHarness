<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "e"
  - var_1: "W(g)"
  - var_2: "o"
  - var_3: "X"
  - var_4: "Le"
  - var_5: "So"
  - var_6: "Q"
  - var_7: "ee"
  - var_8: "te"
  - var_9: "ve"
  - var_10: "le"
  - var_11: "Pe(h,n)(g)"
-->
`${var_0} → ${var_1}`

${var_2}

${var_3}
## Phase 1 — Find candidates (3 correctness angles + 3 cleanup angles + 1 altitude angle + 1 conventions angle, up to 6 each)

Run **8 independent finder angles** in sequence yourself, in THIS context — do NOT spawn subagents for them. Each
surfaces **up to 6 candidate findings** with `file`, `line`, a one-line
`summary`, and a concrete `failure_scenario`.

${var_4}
${var_5}
${var_6}
${var_7}
${var_8}
${var_9}
${var_10}
Pass every candidate with a nameable failure scenario through — finders that
silently drop half-believed candidates are the dominant cause of misses.

## Phase 2 — Dedup only (no verify)

Pool all candidates. Dedup near-duplicates only (same defect, same location, same reason → keep one). Do NOT run verifiers; do NOT re-judge. Sort by severity.

${var_11}
