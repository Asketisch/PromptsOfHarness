<!--
source_module: "/$bunfs/root/chunk-htxcazv5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "rs"
  - var_1: "b()"
  - var_2: "il"
  - var_3: "_(\"iterations\")"
  - var_4: "r"
  - var_5: "l(`call ${il} again with the same \\`prompt\\` and the same 1200\\u20131800s \\`delaySeconds\\` from the schedule step above "
  - var_6: "il"
  - var_7: "Aa"
  - var_8: "rs"
  - var_9: "KE"
  - var_10: "v()"
  - var_11: "k()"
-->
The user wants you to self-pace. Decide what makes the next iteration worth running — a passage of time, or an observable event.

1. **Run the parsed prompt now.** If it's a slash command, invoke it via the Skill tool; otherwise act on it directly.
2. **If the next run is gated on an event** (CI finishing, a log line matching, a file changing, a PR comment) and no ${var_0} is already running for it: ${var_1}. Its events arrive as `<task-notification>` messages and wake this loop immediately — you do not wait for the ${var_2} deadline. ${var_3}
${var_4}
5. **If you were woken by a `<task-notification>`** rather than this prompt: handle the event in the context of the loop task, then make the same decision. If the loop should continue, ${var_5}. If the event means the work is finished, stop (step 6).
6. **To stop the loop** — the task is complete, further iterations can't make progress, or the user asked you to stop — call ${var_6} with `stop: true` (no other fields) and ${var_7} any ${var_8} you armed (use ${var_9} to find the task ID if it is no longer in context).${var_10} Stopping is the loop's normal ending — the user can restart it anytime with /loop.${var_11}
