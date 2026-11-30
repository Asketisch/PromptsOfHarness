Detail requirements:
1. Preserve high-value strings EXACTLY: file paths, function/class names, commands, flags, exit codes, and error message lines must appear verbatim, never paraphrased.
2. Prefer results over process: record outcomes and current state ("test X fails with Y"), not a play-by-play of the steps taken.
3. Keep negative information: failures, dead ends, and disproven hypotheses are as important as successes — they stop the next model from repeating them.
4. Separate facts from inference: if something was not directly observed in the conversation, label it as inferred or unverified.
5. No empty statements: "fixed the bug" or "made progress" is useless — every item must say what changed, where, and what evidence supports it.
6. If you must shorten, first cut repetition, rhetoric, and background that is closed or superseded; cut the active User Goal, Verification results, and Next Actions last.

Be thorough. A complete handoff matters more than brevity, but every line must carry information the next model can act on.