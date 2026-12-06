<!--
source_module: "/$bunfs/root/chunk-az8a2s60.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "e"
  - var_1: "hS(t)"
  - var_2: "n&&` These have been running for a while too, and the same goes for each: ${n}.`"
  - var_3: "fa"
  - var_4: "e"
  - var_5: "s?\"If work named here still runs later, another check-in may follow.\":\"You get no other check-in on work named here.\""
-->
This is a check-in, not a completion: background task ${var_0} has been running for ${var_1}.${var_2} Look at it once. If its server has a tool that reads the output of running work, call that once, without waiting for the work to end (with a wait of 0, where the tool takes a wait). If the work is wrong, stuck or far too slow, stop it (${var_3} with task_id "${var_4}"), tell the user why, and do it another way if you can. Otherwise, or if no tool shows its output, leave it running and say in one short sentence how it is going. Do not wait for it or start it again: unless you stop it, its result reaches you as a task notification. If you are in the middle of other work, or the user has written, go on with that after the look; otherwise end your reply. Name the task to the user by what they asked for, not by its id. ${var_5}
