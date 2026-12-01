<!--
source_module: "/$bunfs/root/chunk-f76gna39.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "n?`1. First ${m}\n2. Then, as the last action of the turn, ${g}`:`1. First ${g}\n2. Then ${m}`"
  - var_1: "r"
  - var_2: "c"
  - var_3: "r"
  - var_4: "yt(e.host).checks?\"a check turns red or green, \":\"\""
  - var_5: "yt(e.host).words&&e.host?.written.why===void 0?\"somebody whose words count writes, \":\"\""
  - var_6: "yt(e.host).end&&e.host?.request.why===void 0?`the ${Le(e.host)} is merged or closed, `:\"\""
  - var_7: "r"
  - var_8: "Qa"
  - var_9: "a"
  - var_10: "r"
  - var_11: "h"
  - var_12: "c"
  - var_13: "yt(e.host).end?`its ${Le(e.host)} is merged, closed or aimed at another branch, `:\"\""
  - var_14: "i"
  - var_15: "!yt(e.host).words?\"\":` Or when somebody whose words Claude Code kept asks on the ${Le(e.host)} that you stop, hold off o"
  - var_16: "Qa"
  - var_17: "x7e({briefMode:MC()})"
  - var_18: "He"
  - var_19: "$t(e)"
-->
## Waiting

A turn that ends without a wake-up ends the watch, but for the one that waits for a background review. So at the end of each pass, unless you are stopping (the start's hand-over has its own delay):
${var_0}

Between your passes Claude Code asks the remote by itself, every two minutes. Once `${var_1}` and `${var_2}` conflict, somebody else pushes to `${var_3}`, ${var_4}${var_5}${var_6}or `${var_7}` is gone or adds nothing any more, it wakes you within a few minutes, whatever delay you gave, though no sooner than ten minutes after it last woke you. Otherwise it puts your wake-up off, so that a quiet watch costs the user no turn. A base that merely moves is no news. Start no wait or poll of your own.

**A turn that a task notification begins** (the review's findings) changes nothing: no edit, no commit, no push. Unless you have stopped, or the user has pressed Esc or started a /loop since, call ${var_8} with the same `prompt` and `delaySeconds: ${var_9}`, and end the turn. The pass that it starts does the work, under these rules.

## Stopping

Claude Code ends the watch by itself once `${var_10}` is gone from `${var_11}` or adds nothing to `${var_12}` any more, ${var_13}another branch is checked out, the session goes into bypass mode or plan mode or loses the fence, or ${var_14} days are over. Stop it yourself when the user says stop.${var_15}

To stop: call ${var_16} with `stop: true` and nothing else, then ${var_17}: where the branch stands, what is still open, why you stopped, and "Run /${var_18} ${var_19} to keep watching."${var_20}
