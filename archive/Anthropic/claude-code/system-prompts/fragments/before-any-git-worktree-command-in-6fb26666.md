<!--
source_module: "/$bunfs/root/chunk-dtkq60t5.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "e"
  - var_1: "t"
  - var_2: "e"
-->
Before any git worktree command in ${var_0}, look through ${var_1} by hand: git keeps one plain directory there per linked worktree, the one that worktree's .git file names (gitdir: followed by its path). Remove any symbolic link with unlink (never rm with a trailing slash, which follows the link) and delete every entry that is not named by the .git file of a worktree you have, a second entry for the same worktree included — code running in a worktree can plant any of these, git worktree prune follows a planted link and empties the directory it points to, and of two entries naming one worktree it keeps whichever name sorts first. Then run git worktree prune in ${var_2}; if git worktree list there still shows this path, run git worktree unlock on it and prune again, until it is no longer listed. Then recreate the worktree (on a new branch if git says the old one is already used by a worktree elsewhere).
