<!--
source_module: "/$bunfs/root/chunk-jge3xgb5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "n?\" (bugs)\":\"\""
  - var_1: "W(o)"
  - var_2: "n?\"origin/HEAD\":\"@{upstream}\""
  - var_3: "n?\"\":`\nAlso flag \\u2014 still from the hunk alone \\u2014 new code that duplicates an existing\nhelper visible in the diff"
  - var_4: "e?`Report ${_e(o)}, most-severe first, in one\n${gO} call with \\`{level, findings}\\` \\u2014 each entry has\n\\`file\\`, \\`li"
-->
`low effort → 1 diff pass${var_0} → no verify → ${var_1}`

## Turn 1 — read

One tool call: read the unified diff (`git diff ${var_2}...HEAD; git diff HEAD`
to cover both committed and uncommitted changes, or `git diff main...HEAD` /
the target passed as an argument). Skip test/fixture
hunks (`test/`, `spec/`, `__tests__/`, `*_test.*`, `*.test.*`,
`fixtures/`, `testdata/`) — test-file changes are not reviewed at this level.
No subagents, no full-file reads.

## Turn 2 — findings

Flag runtime-correctness bugs visible from the hunk alone: inverted/wrong
condition, off-by-one, null/undefined deref where adjacent lines show the value
can be absent, removed guard, falsy-zero check, missing `await`,
wrong-variable copy-paste, error swallowed in a catch that should propagate.${var_3}

Do **not** flag style, naming, perf, missing tests, or anything outside the
hunk.

${var_4}
