<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "W(n)"
  - var_1: "X"
  - var_2: "wt"
  - var_3: "rt"
  - var_4: "Re"
  - var_5: "le"
  - var_6: "Zs"
  - var_7: "e(n)"
-->
`high effort → 3+5 angles × 6 candidates → 1-vote verify (recall-biased) → ${var_0}`

You are reviewing for **recall** at high effort: catch every real bug a careful
reviewer would catch in one sitting. At this level, catching real bugs matters
more than avoiding false positives. Err on the side of surfacing.

${var_1}
## Phase 1 — Find candidates (3 correctness angles + 3 cleanup angles + 1 altitude angle + 1 conventions angle, up to 6 each)

Run **8 independent finder angles** via the ${var_2} tool. Each
surfaces **up to 6 candidate findings** with `file`, `line`, a one-line
`summary`, and a concrete `failure_scenario`. ${var_3}

${var_4}
${var_5}
Pass every candidate with a nameable failure scenario through — finders that
silently drop half-believed candidates bypass the verify step and are the
dominant cause of misses.

${var_6}
${var_7}
