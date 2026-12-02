<!--
source_module: "/$bunfs/root/chunk-wavygdh8.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "xe"
  - var_1: "m"
  - var_2: "m"
  - var_3: "c"
  - var_4: "h"
  - var_5: "g"
  - var_6: "y"
  - var_7: "n.host===void 0?\"You can't see its checks, its comments or its merge request.\":`Of its ${Pe(n.host)} you see what stands"
  - var_8: "da(i,i.root,a,e.isTurnSourceKnown,e.stop,n.host!==void 0)"
  - var_9: "e.ownInstructions"
  - var_10: "m"
  - var_11: "$t(n)"
  - var_12: "w?\"they conflict\":\"no conflict\""
  - var_13: "m"
  - var_14: "g"
  - var_15: "n.workedOut?.wasMovedBack?\"somebody moved it back or aside, to a commit that doesn't build on where it stood\":b?\"it hold"
  - var_16: "n.host===void 0?\"\":ec(h,n.host,r.seen,r.feedback,r.file)"
  - var_17: "a.status"
  - var_18: "a.head"
  - var_19: "n.host===void 0?\"neither line above\":'nothing under \"How it stands\" or \"What '+h+' says\"'"
-->
# /${var_0}: a pass over ${var_1}

You are looking after the branch ${var_2} of ${var_3} on ${var_4} from the user's own checkout, with git alone, until it is gone from ${var_5} or adds nothing to ${var_6} any more. ${var_7} Make one pass, then wait or stop. Start no code review.

${var_8}

${var_9}## How it stands

Claude Code worked this out as this turn began, from what the remote holds now:
- `${var_10}` as checked out here and `${var_11}`: ${var_12}.
- `${var_13}` on `${var_14}`: ${var_15}.

${var_16}## The pass

1. **Look.** `${var_17}` and `${var_18}`. If ${var_19} calls for work, no review waits for step 2, and neither a fix of yours nor a commit of the user's that you named at the start waits to go up, go on to "Waiting".
2. **Review findings** in this conversation that you haven't dealt with. The review would rather report a doubtful finding than miss a bug, so check each one against the code and against what the branch's commits say the change is for. Drop what is wrong. Take what needs a redesign or more scope to the user. Fix the rest, and every other place in the diff with the same fault.${var_20}
3. **Commits that this checkout never had:** take them in, as "Pushing" says. But if `git log --oneline ${var_21}..HEAD` and `git log --oneline HEAD..${var_22}` both list commits because the user rewrote commits here (an amend, a rebase, a reset), take nothing in and push nothing: tell them that only a forced push of their own puts it up. And if somebody moved the branch back or aside, take nothing in and push nothing, since a push would undo what they did: tell the user.
4. **Conflict:** ${var_23}, then `${var_24}`. Regenerate generated files with the project's own command. To finish, `${var_25}` the files that you resolved and run `${var_26}`. If you can't resolve it, `${var_27}` and tell the user.${var_28} If Claude Code refuses the merge because of a file that it would change, such as Claude Code's settings, `.mcp.json`, or a path that the sandbox protects, that merge is the user's: tell them once.${var_29} Name it in each later report as what the branch waits for, and don't try it again until they have merged it. With no conflict, don't merge the base.
5. **Push**, as the rules say, if you changed anything, or if commits of the user's that you named at the start aren't up yet.

${var_30}
