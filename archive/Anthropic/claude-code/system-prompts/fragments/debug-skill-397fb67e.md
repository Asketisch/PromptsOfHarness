<!--
source_module: "/$bunfs/root/chunk-va8t11e1.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "r?\"\":`\n## Debug Logging Just Enabled\n\nDebug logging was OFF for this session until now. Nothing prior to this /debug inv"
  - var_1: "h"
  - var_2: "y"
  - var_3: "w"
  - var_4: "e||\"The user did not describe a specific issue. Read the debug log and summarize any errors, warnings, or notable issues"
  - var_5: "En(\"userSettings\")"
  - var_6: "En(\"projectSettings\")"
  - var_7: "En(\"localSettings\")"
  - var_8: "Ie"
  - var_9: "vXi"
-->
# Debug Skill

Help the user debug an issue they're encountering in this current Claude Code session.
${var_0}
## Session Debug Log

The debug log for the current session is at: `${var_1}`

${var_2}

For additional context, grep for [ERROR] and [WARN] lines across the full file.

${var_3}

## Issue Description

${var_4}

## Settings

Remember that settings are in:
* user - ${var_5}
* project - ${var_6}
* local - ${var_7}

## Instructions

1. Review the user's issue description
2. The last ${var_8} lines show the debug file format. Look for [ERROR] and [WARN] entries, stack traces, and failure patterns across the file
3. Consider launching the ${var_9} subagent to understand the relevant Claude Code features
4. Explain what you found in plain language
5. Suggest concrete fixes or next steps
