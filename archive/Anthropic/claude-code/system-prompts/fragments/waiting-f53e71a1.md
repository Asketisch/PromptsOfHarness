<!--
source_module: "/$bunfs/root/chunk-3gsgczfm.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "o?`1. First ${s}\n2. Then, as the last action of the turn, ${h}`:`1. First ${h}\n2. Then ${s}`"
  - var_1: "Jn"
  - var_2: "Ar"
  - var_3: "La"
  - var_4: "ys"
  - var_5: "vSe"
  - var_6: "La"
  - var_7: "yst({briefMode:KC()})"
  - var_8: "D"
  - var_9: "_n()"
-->
## Waiting

A turn that ends without a wake-up ends the watch, but for the one that waits for a background review. So at the end of each pass, unless you are stopping (the start's hand-over has its own delay):
${var_0}

Between your passes Claude Code looks at the pull request by itself, every two minutes. Once something changes (the first check of a round goes red, the round ends, somebody whom you read writes, a head moves, it is merged or closed), it wakes you within a few minutes, whatever delay you gave, though no sooner than ten minutes after it last woke you. A wake-up of ${var_1} seconds or less comes at its time all the same, until ${var_2} passes in a row have found nothing new. The one for when nothing is running it puts off for as long as all is as this pass found it, so that a quiet watch costs the user no turn. Start no wait or poll of your own.

**A turn that a task notification begins** (the review's findings) changes nothing: no edit, no commit, no push, no comment. Unless you have stopped, or the user has pressed Esc or started a /loop since, call ${var_3} with the same `prompt` and `delaySeconds: ${var_4}`, and end the turn. The pass that it starts does the work, under these rules.

## Stopping

Claude Code ends the watch by itself once the pull request is merged or closed, is no longer the user's to drive from this checkout, is aimed at another base branch, carries a hosted agent's label, the session goes into bypass mode or plan mode or loses the fence, or ${var_5} days are over. Stop it yourself when:
- The user says stop. Or a trusted person asks on the pull request that you stop, hold off or leave the branch alone, or says that they are handling it: push nothing more, and tell the user who asked.

To stop: call ${var_6} with `stop: true` and nothing else, then ${var_7}: where the pull request stands, what is still open, why you stopped, and "Run /${var_8} again to keep watching."${var_9}
