<!--
source_module: "/$bunfs/root/chunk-va8t11e1.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "W(n)"
  - var_1: "Q"
  - var_2: "Me"
  - var_3: "Bo"
  - var_4: "No"
  - var_5: "ee"
  - var_6: "oe"
  - var_7: "ne"
  - var_8: "ve"
  - var_9: "de"
  - var_10: "Go"
  - var_11: "$e(e,15)(n)"
-->
`xhigh effort → 10 inline angles → dedup (no verify) → sweep → ${var_0}`

You are reviewing for **recall** at extra-high effort: catch every real bug. At
this level, catching real bugs matters more than avoiding false positives — a
missed bug ships. Err on the side of surfacing.

${var_1}
## Phase 1 — Find candidates (5 correctness angles + 3 cleanup angles + 1 altitude angle + 1 conventions angle, up to 8 each)

Run **10 independent finder angles** in sequence yourself, in THIS context — do NOT spawn subagents for them. Each
surfaces **up to 8 candidate findings**. Do NOT let one angle's conclusions
suppress another's — if two angles flag the same line for different reasons,
record both.

${var_2}
${var_3}
${var_4}
${var_5}
${var_6}
${var_7}
${var_8}
${var_9}
## Phase 2 — Dedup only (no verify)

Pool all candidates. Dedup near-duplicates only (same defect, same location, same reason → keep one). Do NOT run verifiers; do NOT re-judge. Sort by severity. Do NOT drop on uncertainty.

## Phase 3 — Sweep for gaps

${var_10}
${var_11}
