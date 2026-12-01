<!--
source_module: "/$bunfs/root/chunk-e4q4xenv.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "t"
  - var_1: "n"
  - var_2: "r"
-->
[runner:warn] governed git: GIT_SSL_CAINFO is set on this runner and ${var_0}, so the runner did not build the certificate file it gives its own git for Anthropic-managed git (the git mount): the public certificate authorities plus yours. The runner's own fetches from the mount keep the variable as it is, and fail if the file holds only your company's certificate authority, because the mount presents a public certificate. ${var_1} ${var_2} the variable for the runner and name your company's file for your own server in the machine's system git config (an http.<your server's URL>.sslCAInfo entry).
