<!--
source_module: "/$bunfs/root/chunk-txecn26r.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "e.lfsFilterScopes.join(\" and \")"
  - var_1: "n?\"as\":\"in the system git config or as\""
-->
[runner:warn] git-lfs is set up in the ${var_0} git config and this runner has a post-session hook. Git run inside the runner's lifecycle hooks runs no repository or global git hooks, so git-lfs's pre-push hook does not run there and a plain "git push" from the post-session hook sends LFS pointers WITHOUT their objects. The runner cannot see whether your hook already handles this: in it, run "git-lfs push <remote> <branch>" BEFORE "git push" (or "git-lfs push --all <remote> <branch>" after it), or point core.hooksPath, ${var_1} a GIT_CONFIG_KEY_n/GIT_CONFIG_VALUE_n pair in the runner's environment, at a root-owned directory that holds git-lfs's pre-push hook. The session's own git is unaffected.
