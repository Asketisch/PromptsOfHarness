<!--
source_module: "/$bunfs/root/chunk-23hcwkkt.js"
ccVersion: "2.1.337"
-->
@internal The subagent has not ended: it finished a turn and waits for agents it started or resumed. `summary` is not its result, and its owner gets no <task-notification> message for this turn. Sent only as true, with status 'completed'. The wait is over at the task's next task_started or <task-notification> message, or at a task_updated with status 'killed', which can be all that a stop sends, and which also comes when Claude Code gives up waking the subagent and nothing else can wake it (a later message can still resume it). None of these comes if Claude Code exits meanwhile, or if an agent that it waits for never reports. Absent otherwise, and from CLIs that predate it.
