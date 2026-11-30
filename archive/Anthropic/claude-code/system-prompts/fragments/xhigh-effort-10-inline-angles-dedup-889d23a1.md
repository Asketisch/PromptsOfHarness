<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "W(o)"
  - var_1: "X"
  - var_2: "Le"
  - var_3: "Lo"
  - var_4: "So"
  - var_5: "Q"
  - var_6: "ee"
  - var_7: "te"
  - var_8: "ve"
  - var_9: "le"
  - var_10: "Oo"
  - var_11: "Pe(e,15)(o)"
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
