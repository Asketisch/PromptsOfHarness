<!--
source_module: "/$bunfs/root/chunk-frtdg2vc.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "ys"
  - var_1: "_()"
  - var_2: "La"
  - var_3: "E(\"iterations\")"
  - var_4: "s"
  - var_5: "a(`call ${La} again with the same \\`prompt\\` and the same 1200\\u20131800s \\`delaySeconds\\` from the schedule step above "
  - var_6: "La"
  - var_7: "fa"
  - var_8: "ys"
  - var_9: "NE"
  - var_10: "O()"
  - var_11: "b()"
-->
The user wants you to self-pace. Decide what makes the next iteration worth running — a passage of time, or an observable event.

1. **Run the parsed prompt now.** If it's a slash command, invoke it via the Skill tool; otherwise act on it directly.
2. **If the next run is gated on an event** (CI finishing, a log line matching, a file changing, a PR comment) and no ${var_0} is already running for it: ${var_1}. Its events arrive as `<task-notification>` messages and wake this loop immediately — you do not wait for the ${var_2} deadline. ${var_3}
${var_4}
5. **If you were woken by a `<task-notification>`** rather than this prompt: handle the event in the context of the loop task, then make the same decision. If the loop should continue, ${var_5}. If the event means the work is finished, stop (step 6).
6. **To stop the loop** — the task is complete, further iterations can't make progress, or the user asked you to stop — call ${var_6} with `stop: true` (no other fields) and ${var_7} any ${var_8} you armed (use ${var_9} to find the task ID if it is no longer in context).${var_10} Stopping is the loop's normal ending — the user can restart it anytime with /loop.${var_11}
