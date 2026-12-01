<!--
source_module: "/$bunfs/root/chunk-m6d8h7yd.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "d"
  - var_1: "is"
  - var_2: "b()"
  - var_3: "Qa"
  - var_4: "_(\"ticks\")"
  - var_5: "I"
  - var_6: "A(`call ${Qa} again with \\`${u}\\` and the same 1200\\u20131800s \\`delaySeconds\\` (the ${is} remains the wake signal; the "
  - var_7: "Qa"
  - var_8: "$a"
  - var_9: "is"
  - var_10: "eT"
  - var_11: "v()"
  - var_12: "k()"
-->
1. **Run ${var_0} now**, following the instructions inlined below.
2. **If the next tick is gated on an event** (CI finishing, a PR comment, a log line) and no ${var_1} is already running for it: ${var_2}. Its events wake this loop immediately — you do not wait for the ${var_3} deadline. ${var_4}
${var_5}
5. **If woken by a `<task-notification>`** rather than this prompt: handle the event, then make the same decision. If the loop should continue, ${var_6}. If the event means the work is finished, stop (step 6).
6. **To stop the loop** — the task is complete, further iterations can't make progress, or the user asked you to stop — call ${var_7} with `stop: true` (no other fields) and ${var_8} any ${var_9} you armed (use ${var_10} to find the task ID if it is no longer in context).${var_11} Stopping is the loop's normal ending — the user can restart it anytime with /loop.${var_12}
