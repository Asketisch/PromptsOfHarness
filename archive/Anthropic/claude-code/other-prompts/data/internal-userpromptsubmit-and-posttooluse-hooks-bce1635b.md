<!--
source_module: "/$bunfs/root/chunk-km97xqf9.js"
ccVersion: "2.1.333"
-->
@internal UserPromptSubmit and PostToolUse hooks of the official security-guidance plugin only. On UserPromptSubmit: if true, the prompt goes to the model without waiting for this hook, the hook's output is ignored, and tools wait until it exits or times out. On PostToolUse: the hook must also state a `timeout` of at most 30 seconds, or this key is ignored. If true, the next request goes without waiting for this hook, and nothing of the reply is shown and no tool runs until the hook exits or times out. If the hook adds context or blocks, the reply is dropped and the request is sent again with it. Such a hook can't rewrite the tool's output: the output may have left by then, so a rewrite is dropped.
