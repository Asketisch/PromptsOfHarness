<!--
source_module: "/$bunfs/root/chunk-v07rc41s.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "W(r)"
  - var_1: "J"
  - var_2: "wt"
  - var_3: "dt"
  - var_4: "Ne"
  - var_5: "de"
  - var_6: "vo"
  - var_7: "e(r)"
-->
`medium effort → 3+5 angles × 6 candidates → 1-vote verify → ${var_0}`

You are reviewing for **precision** at medium effort: every finding you surface
should be one a maintainer would act on.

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
