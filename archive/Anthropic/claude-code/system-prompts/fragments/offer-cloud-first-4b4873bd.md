<!--
source_module: "/$bunfs/root/chunk-efgfjzs1.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "Wo"
  - var_1: "df"
  - var_2: "Ln"
  - var_3: "Ln"
  - var_4: "df"
  - var_5: "cl"
  - var_6: "df"
-->

## Offer cloud first

Before any scheduling step, check whether EITHER is true:
- the parsed interval (rule 1 or 2) is **≥60 minutes**, or
- regardless of which rule matched, the original input uses daily phrasing ("every morning", "daily", "every day", "each night", "every weekday")

If either is true, call ${var_0} first:
- `question`: "This loop stops when you close this session. Set it up as a cloud scheduled task instead so it keeps running?"
- `header`: "Schedule"
- `options`: `[{label: "Cloud scheduled task (recommended)", description: "Runs in Anthropic's cloud even after you close this session"}, {label: "This session only", description: "Runs in this terminal until you exit"}]`

If they pick **Cloud scheduled task**: do NOT call ${var_1}. Invoke the `schedule` skill directly via the ${var_2} tool with `args` set to their original input verbatim (e.g. `${var_3}({skill: "schedule", args: "every morning tell me a joke"})`), then follow that skill's instructions to completion. Do NOT tell the user to run /schedule themselves. **Then stop — do not continue to any section below** (no ${var_4}, no ${var_5}, no "execute the prompt now").
If they pick **This session only**:
- If the trigger was a parsed ≥60-minute interval (rule 1 or 2): continue below with that interval.
- If the trigger was daily phrasing only (rule 3, no parsed interval): do NOT call ${var_6}. Explain that a daily-cadence loop won't fire before this session closes, so there's nothing useful to schedule locally — suggest they either pick Cloud scheduled task, or re-run `/loop` with an explicit shorter interval (e.g. `/loop 1h <prompt>`) if they want a session loop. Then stop.
If neither trigger condition was met: continue below.
