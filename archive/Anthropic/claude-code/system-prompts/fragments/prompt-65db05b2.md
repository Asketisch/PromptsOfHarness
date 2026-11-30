<!--
source_module: "/$bunfs/root/chunk-htxcazv5.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "p"
  - var_1: "o"
  - var_2: "zf"
  - var_3: "c"
  - var_4: "f"
  - var_5: "m"
  - var_6: "d"
  - var_7: "n"
  - var_8: "r"
  - var_9: "l"
-->
${var_0}

## Action

1. Convert `${var_1}` to a 5-field cron expression. Supported suffixes: `s` → ceil to nearest minute, `m` (minutes), `h` (hours), `d` (days). Examples: `5m` → `*/5 * * * *`, `1h` → `0 * * * *`, `1d` → `0 0 * * *`. If the interval doesn't cleanly divide its unit, round to the nearest clean interval and tell the user what you rounded to.
2. Call ${var_2} with:
   - `cron`: the expression from step 1
   - `prompt`: the literal string `${var_3}` — ${var_4}
   - `recurring`: `true`
3. Briefly confirm: ${var_5}
4. **Then immediately run ${var_6} now**, following the instructions inlined below. Don't wait for the first cron fire.
${var_7}
${var_8}

${var_9}
