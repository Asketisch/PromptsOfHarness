<!--
source_module: "/$bunfs/root/chunk-dtkq60t5.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "e"
  - var_1: "y"
  - var_2: "u"
  - var_3: "u"
  - var_4: "T(k(u,\".git\",\"commondir\"),\"the commondir file in its .git\")"
  - var_5: "u"
  - var_6: "T(y,\"that directory\")"
-->
Refusing to use ${var_0} as an isolation worktree: it is under ${var_1}, so ${var_2} must list it as a worktree, but ${var_3}'s own repository could not be confirmed. Usual causes: its .git is a pointer file or symlink whose target does not name it back (a --separate-git-dir clone, for one) or is empty or left over, a stray file named commondir in its git directory (for an ordinary checkout, ${var_4} — deleting that one file is the fix), or ${var_5} itself sitting in another checkout's .claude/worktrees. Fix that (or remove a left-over .git file) and retry, or create the worktree somewhere that is not inside ${var_6}.
