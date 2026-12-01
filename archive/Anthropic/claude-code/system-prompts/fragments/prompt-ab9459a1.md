<!--
source_module: "/$bunfs/root/chunk-v07rc41s.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "e"
  - var_1: "n"
  - var_2: "li"
  - var_3: "b?we:J"
  - var_4: "r"
  - var_5: "r"
  - var_6: "b?\"short\":\"one-line\""
  - var_7: "h"
  - var_8: "b?Ae(\"the same\"):de"
  - var_9: "C"
  - var_10: "b?`${ko}\n`:\"\""
  - var_11: "w(g,b?xe:void 0)"
  - var_12: "di"
-->
`${var_0}`

${var_1}

${var_2}
${var_3}## Phase 1 — Find candidates (${var_4} angles, single pass)

Work through **${var_5} angles** yourself, in sequence, in this same
context — do not spawn subagents. Each surfaces candidate findings with
`file`, `line`, a ${var_6} `summary`, and a concrete `failure_scenario`.

${var_7}
${var_8}
## Phase 2 — Dedup and self-check (no subagent verify)

Dedup near-duplicates (same defect, same location, same reason → keep one).
Re-check each remaining candidate yourself against the diff before keeping it.
${var_9}
${var_10}${var_11}${var_12}
