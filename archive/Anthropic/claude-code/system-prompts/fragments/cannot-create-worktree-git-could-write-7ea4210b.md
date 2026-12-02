<!--
source_module: "/$bunfs/root/chunk-0kgv35wn.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "r"
  - var_1: "ZM(Xe)"
-->
Cannot create worktree "${var_0}": git could write outside this repository through ${var_1} or a folder on the way to it, which is a link, a symbolic ref, a list naming another path or another entry that is not a plain file, or could not be checked. Checkouts made by git-new-workdir or older versions of Android's repo tool, and copies made with hard links (with cp -al, say), have such entries: use a plain clone instead. Otherwise a command run earlier may have planted it: look at that entry before changing anything.
