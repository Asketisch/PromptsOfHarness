<!--
source_module: "/$bunfs/root/chunk-shv653jw.js"
ccVersion: "2.1.334"
-->
@internal True for a run of a resumed subagent (local_agent) that the tool call which resumed it waits for, as SendMessage does when background tasks are disabled; its task_started, if one is sent, names that call in tool_use_id. The run has ended by the time that call returns or throws, even when the wait is aborted. Its report goes into that call's result. A follow-up turn can still come when it ends: where the agent's owner is not the caller, the owner may get the report as a notification too. A call can also let its run go to the background: background_tasks_changed then lists the run without the field, the run goes on after the call returns, and its report comes as a task notification. A later resume that nothing waits for starts a new run without the field.
