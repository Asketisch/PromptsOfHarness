<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal Present where an MCP task's (task_type mcp_task) entry in Claude Code's task list ended. With tool_use_id and status it tells a host that missed task_started, or has forgotten it, what ended and how long it ran. After a stop, or a failed call that Claude Code had moved to the background, the server may still finish the work. Absent on other task types; where the tool call that was answered with the task still waited for it when the entry ended (such a task was never in the background, and the call's own result tells how it ended; a stop that first ends the call's wait, as a Stop of the whole turn does, closes with the times); and where the entry's end says nothing of how the work ended: for example a `claude -p` that exits and leaves the task running, a task that its MCP server completed while saying that the work is still running, and a task whose ending Claude Code could not fetch or read.
