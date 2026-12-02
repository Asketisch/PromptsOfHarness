<!--
source_module: "/$bunfs/root/chunk-7mp7gmxk.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "e"
  - var_1: "Xme"
  - var_2: "e"
  - var_3: "x"
  - var_4: "e===\"/ship\"?e:`/${In}`"
-->
Usage: ${var_0} [low|medium|high|xhigh|max] [pull request number or URL] [+bot ...]
On GitHub, with no pull request yet, commits and pushes your work and opens one (public repository: commit first). Reviews your change in this session, then watches the pull request for up to ${var_1} days.
+bot also reads that bot's comments. /ship stop ends the watch. ${var_2} terms shows the full terms.
On another host, it reviews the branch that is checked out. If that branch is pushed, it watches it too. If not, Claude may offer to commit and push it, and then /${var_3} starts the watch. ${var_4} origin/main names the base branch.
