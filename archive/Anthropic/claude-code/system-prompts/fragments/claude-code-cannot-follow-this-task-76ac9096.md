<!--
source_module: "/$bunfs/root/chunk-77wg3x8g.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "r"
  - var_1: "k?\" Checking stops when this session ends, and starts again if the session is resumed.\":\"\""
  - var_2: "d"
  - var_3: "d===\"\"?\"and that it is still checking\":\"that it is still checking, and what they can do\""
-->
Claude Code cannot follow this task on its server at the moment: ${var_0}.
It did not cancel the task, which may still be running there or may have ended. Its outcome is not known, so do not report it as done or failed. Claude Code keeps checking, less often, while this session runs, and you will get another notification if it learns how the task ended.${var_1}${var_2}
Tell the user in two or three sentences that Claude Code cannot follow the task at the moment, why, ${var_3}. Unless the user asks, do not call the tool again (that may repeat the work), stop the task, or wait for it. Do nothing else because of this notice.
