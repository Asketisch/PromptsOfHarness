<!--
source_module: "/$bunfs/root/chunk-1qtd0x3y.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "$P"
  - var_1: "e===\"all\"?\"every finding that survives, no maximum,\":`at most ${e} ${O(e,\"entry\",\"entries\")}`"
  - var_2: "o?\"`severity`, \":\"\""
  - var_3: "n"
  - var_4: "e===\"all\"?\"Keep every finding that survives. There is no maximum.\":`If more than ${e} survive, keep the ${e} most severe"
  - var_5: "o?`\n${go}`:\"\""
-->
## Output

Call the ${var_0} tool once to report this review's results
with `{level, findings}`. `findings` is ${var_1} ranked
most-severe first; each entry has `file`, `line`, `summary`,
`short_summary` — the claim compressed to ≤60 characters, no rationale
or consequence clause — `failure_scenario`, ${var_2}and `category` — a short kebab-case slug for the angle
that produced it (${var_3}, or a more specific slug like
`test-coverage` when one fits better) — plus `verdict` when a verify pass
produced one. ${var_4} If
nothing survives verification, call it with an empty array. Do not also print
the findings as text, and do not create or publish an artifact of the review -
the tool call is the report.
${var_5}
