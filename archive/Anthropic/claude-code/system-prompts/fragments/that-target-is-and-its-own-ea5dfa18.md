<!--
source_module: "/$bunfs/root/chunk-v07rc41s.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "e"
  - var_1: "r"
  - var_2: "g?\", or of another repository\":\"\""
  - var_3: "v?\" Apply a fix only to a file that already has the diff's added lines, and list every other finding as skipped.\":\"\""
  - var_4: "h?`\nSome sessions have a gh with no \\`pr diff\\` command. Only if gh itself says so, run this in its place, alone too:\n\n\\"
  - var_5: "k"
-->
That target is ${var_0}, and its own diff is this review's scope. Get the diff with this command, run alone, with nothing chained, piped or redirected:

```
${var_1}
```

It replaces every `git diff` command that the instructions below give for gathering the diff. This checkout may be on another branch${var_2}, and must stay as it is: before you lean on a file here for context, check that it already has the diff's added lines, and where it does not, judge from the diff alone and report nothing from that file. If you start subagents, give each one the diff itself and this warning: they see none of this.${var_3}
${var_4}
${var_5}

Use the quoted words only where you could not read the diff. Where you did read it, leave them out altogether.
