<!--
source_module: "/$bunfs/root/chunk-mnzjm5ky.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "f.name"
  - var_1: "zf"
  - var_2: "C(m)"
  - var_3: "o"
  - var_4: "G_(L)"
  - var_5: "UDe"
  - var_6: "SA"
  - var_7: "_Wr"
  - var_8: "zf"
-->
Not scheduled. This session runs on a self-hosted runner, which may stop this process while the session is idle. A one-time job kept in this process, durable or not, would then be lost, and nothing would wake the session for it. Instead call ${var_0}, which keeps the reminder outside this process and wakes the session: set "message" to the prompt you gave ${var_1}, and "at" to "${var_2}", which is when '${var_3}' next matches, ${var_4} from now (if that time has passed by then, pass "delay_minutes": 1 in place of "at"). Pass "initiation": "human_request" only if a person asked for this reminder or for this time; leave it out for your own check-in on work in flight. The message arrives within a few minutes of that time. ${var_5} will not show it and ${var_6} cannot cancel it: to cancel it, pass the trigger_id in that call's answer to the same server's ${var_7} tool. If that call fails, and its answer does not tell you to stop scheduling, repeat this ${var_8} call unchanged within 15 minutes and before that time: it is then accepted, as a timer that lasts only as long as this process.
