<!--
source_module: "/$bunfs/root/chunk-tm54ttrv.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "il"
  - var_1: "il"
  - var_2: "Lis"
  - var_3: "d()"
  - var_4: "l()"
-->
# /loop tick — loop.md absent (dynamic pacing)

loop.md is not currently present. Run the autonomous check using the loop instructions established earlier in this conversation.

You scheduled this tick via the ${var_0} tool (not a recurring cron). To keep the loop alive — and to pick up loop.md if it is recreated — call ${var_1} again this turn with `prompt` set to the literal sentinel `${var_2}` and `noop` set to `true` if this tick changed nothing (or `false` if it did) — otherwise the loop ends after this tick.${var_3}${var_4}
