<!--
source_module: "/$bunfs/root/chunk-dtkq60t5.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "e"
  - var_1: "E"
  - var_2: "P(E)"
  - var_3: "u"
  - var_4: "u"
  - var_5: "u"
  - var_6: "w"
  - var_7: "w"
-->
Refusing to use ${var_0} as an isolation worktree: ${var_1} or ${var_2} is a symbolic link or junction (or ${var_3}'s own path could not be resolved), so the worktree is not really inside ${var_4} and cannot be checked against ${var_5}'s own records. Claude Code never creates such a link. If you made it yourself, open the worktree by its real path instead, or replace the link with a real directory and recreate the worktree from ${var_6}. If you did not, treat the worktree as tampered with: run no git in it, copy out what you need, delete it, and recreate it from ${var_7}.
