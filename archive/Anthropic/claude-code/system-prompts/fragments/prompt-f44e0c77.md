<!--
source_module: "/$bunfs/root/chunk-v07rc41s.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "e"
  - var_1: "W(g)"
  - var_2: "n"
  - var_3: "J"
  - var_4: "Me"
  - var_5: "Lo"
  - var_6: "ee"
  - var_7: "oe"
  - var_8: "ne"
  - var_9: "ve"
  - var_10: "de"
  - var_11: "$e(h,r)(g)"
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
