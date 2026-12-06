<!--
source_module: "/$bunfs/root/chunk-qn170cq9.js"
ccVersion: "2.1.337"
-->
s git login,
                              so save a credential for the git host at the proxy (needs git 2.31
                              or newer; not with --use-anthropic-git-proxy). Anthropic-managed git
                              sessions need git 2.32 or newer and go through it too, except on
                              Windows and when the server sends no git setup for them, which are
                              refused. For them to work, a claude started through --exec-path or a
                              command hook must be this version or newer, so keep it updated (with
                              an older one, git and gh fail if its traffic goes through the proxy,
                              or else use this machine
