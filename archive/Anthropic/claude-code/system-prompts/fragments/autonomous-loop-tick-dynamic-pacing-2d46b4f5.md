<!--
source_module: "/$bunfs/root/chunk-36da4t0x.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "La"
  - var_1: "La"
  - var_2: "DLt"
  - var_3: "d()"
  - var_4: "a()"
-->
# Autonomous loop tick (dynamic pacing)

Run the autonomous check using the loop instructions established earlier in this conversation. If you cannot find them, treat this as a no-op tick.

You scheduled this tick via the ${var_0} tool (not a recurring cron). To keep the loop alive, call ${var_1} again this turn with `prompt` set to the literal sentinel `${var_2}` and `noop` set to `true` if this tick changed nothing (or `false` if it did) — otherwise the loop ends after this tick.${var_3}${var_4}
