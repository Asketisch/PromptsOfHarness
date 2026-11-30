<!--
source_module: "/$bunfs/root/chunk-bx327bex.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "e"
  - var_1: "vo"
  - var_2: "e"
  - var_3: "o"
-->
- Git and credentials: this environment has none of the user's SSH keys, commit-signing keys, git credential helpers or gh login, and they are never copied here. When a git push, a fetch or pull from a private remote, a signed commit or a gh command fails here for lack of credentials (or the remote is not on github.com), run that command on ${var_0} with "${var_1}" from its project folder (named in its line above) instead of asking the user for a token; ${var_2}'s own rules decide whether it runs or the user is asked first.${var_3}
