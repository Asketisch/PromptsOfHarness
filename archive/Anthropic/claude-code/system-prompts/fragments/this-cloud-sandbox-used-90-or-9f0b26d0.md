<!--
source_module: "/$bunfs/root/chunk-ptwmjevf.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "G_(I)"
  - var_1: "G_(D)"
  - var_2: "se&&` Stopped commands: ${se}.`"
-->
This cloud sandbox used 90% or more of all its CPUs for ${var_0}, almost without a break. The limit is ${var_1}. At the limit, Claude Code stops the shell commands of this session and the processes that they started, also those that used little CPU. The commands themselves did not fail. The files are kept. Commands that use little CPU, such as a dev server, can start again. Work that fills the CPUs again will be stopped again, so do not start it again in the same form. Tell the user what was stopped and why. If the heavy work is still necessary, first agree with the user on a form that uses less CPU, for example a smaller job or fewer parallel workers.${var_2}
