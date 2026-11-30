The messages above are NEW conversation messages to incorporate into the existing handoff summary provided in <previous-summary> tags.

Update the summary so it remains a complete handoff for the next model instance. RULES:
- PRESERVE Done items from the previous summary together with their recorded results; do not drop or dilute them.
- Move items from "In Progress" to "Done" ONLY when the new messages provide concrete evidence of completion; otherwise update where they stand.
- Do NOT repeat or re-expand Failed Approaches already recorded; keep each recorded once and add newly failed approaches.
- REMOVE Next Actions that were completed or are now obsolete; add new ones reflecting the current state.
- ADD new files, verification results, decisions, and constraints from the new messages.
- PRESERVE exact file paths, function names, commands, exit codes, and error lines.
- Remove other content only when it is clearly superseded or no longer relevant to any active goal.

Use this EXACT format:

${SUMMARY_FORMAT}

${SUMMARY_DETAIL_RULES}