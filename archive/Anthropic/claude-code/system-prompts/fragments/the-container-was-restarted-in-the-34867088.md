<!--
source_module: "/$bunfs/root/chunk-xsefza6y.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "r.join(`\n`)"
  - var_1: "Tn"
-->
The container was restarted in the middle of a turn. You launched each agent in this list in that turn. Each is now stopped, and its result never reached you.
${var_0}
If you still need an agent's result, resume it rather than launch it again: send a message to its agent id with the ${var_1} tool. It continues from its saved transcript, which still holds its task, so it is enough to ask it to continue from where it stopped. You get its result when it is done. If the resume fails, launch the agent again.
