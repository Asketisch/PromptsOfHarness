---
tool: repl
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-repl-asynchronous-output-and-polling-instructions.md
evidence_paths:
  - system-prompts/tool-description-repl-asynchronous-output-and-polling-instructions.md
  - system-prompts/tool-description-repl-call-batching-costs.md
  - system-prompts/tool-description-repl-dispatched-script-execution-and-event-delivery.md
  - system-prompts/tool-description-repl-persistent-helper-interface.md
  - system-prompts/tool-description-repl-script-and-shell-timeouts.md
  - system-prompts/tool-description-repl.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `repl`

## 1. Description（模型可见描述）

### repl-asynchronous-output-and-polling-instructions

<!--
name: "Tool Description: REPL asynchronous output and polling instructions"
description: "Explains inline versus dispatched REPL results, asynchronous event formats, Poll waiting and how to avoid launching a running script twice"
ccVersion: "2.1.329"
variables:
  - "MATH_OBJECT"
  - "GET_REPL_INLINE_WAIT_TIMEOUT_MS_FN"
  - "IS_REPL_JSON_EVENT_FORMAT_ENABLED"
  - "POLL_TOOL_NAME"
  - "ARE_BACKGROUND_SHELLS_DISABLED_FN"
-->

How output arrives: a script that finishes within about ${MATH_OBJECT.round(GET_REPL_INLINE_WAIT_TIMEOUT_MS_FN()/1000)} s comes back as the `REPL` call's own result, a `<repl-output eval="N">` element holding `<log>` lines and the `<result>` (or `<error>`). One still running by then returns `(dispatched #N)` instead, runs on, and no longer holds up the scripts after it: its output arrives as an ${IS_REPL_JSON_EVENT_FORMAT_ENABLED?'`<event kind="repl-eval">` element whose body is one JSON object (`eval` is the script's number, with its `log` lines and its `result` or `error`)':'`<event kind="repl-eval" eval="N">` element with the same children'}, in a `${POLL_TOOL_NAME}` result or before your next turn, with an `<event kind="repl-status">` ${IS_REPL_JSON_EVENT_FORMAT_ENABLED?"element":"line"} meanwhile saying what is still pending. A receipt means the script is running, so issuing it again would run it twice. Scripts start in call order.

Waiting: `${POLL_TOOL_NAME}` returns as soon as something arrives; while a script or a background task (a context, say) is still running, a wait with nothing to deliver ends just before the prompt cache would expire (about 5 minutes, or about an hour on a 1-hour cache) in a status line saying what is still pending, so you can poll again. Sent in the same turn as a `REPL` call it waits for that call's script: a long one (a test suite, a build) then costs no extra round trip, and one that has already come back ends the wait at once. When nothing else needs doing while a long script or a context runs, ending your turn works too: its result or notification starts your next turn when it lands, and waiting that way costs nothing. A shell command with no timeout of its own ${ARE_BACKGROUND_SHELLS_DISABLED_FN()?"is stopped after 10 minutes (background tasks are off in this session, so what the note on `$` says about the background does not apply)":"moves to the background after 10 minutes"}, so give a long build a longer timeout (up to 2 hours) to await it.

### repl-call-batching-costs

<!--
name: "Tool Description: REPL call batching costs"
description: "Explains model round-trip costs and encourages gathering independent evidence together inside one REPL call"
ccVersion: "2.1.329"
-->
What a `REPL` call costs: each call is a full model round-trip — the whole conversation is re-read before your script runs, and you wait for the reply — while the work inside a script (shell commands, file reads, searches, tool calls) is comparatively free, and runs concurrently when you fan it out with `Promise.all`. So the expensive thing is coming back to decide, not doing more in one go: gather what a decision could plausibly need in the script you are already writing, and come back for another call when the next step depends on what this one shows you.

### repl-dispatched-script-execution-and-event-delivery

<!--
name: "Tool Description: REPL dispatched script execution and event delivery"
description: "Explains ordered script dispatch, detachment with shared variables, automatic event delivery after tool calls and waiting without duplicate execution"
ccVersion: "2.1.329"
variables:
  - "MATH_OBJECT"
  - "GET_REPL_DETACH_TIMEOUT_MS_FN"
  - "REPL_TOOL_NAME"
  - "POLL_TOOL_NAME"
  - "IS_REPL_JSON_EVENT_FORMAT_ENABLED"
  - "ARE_BACKGROUND_SHELLS_DISABLED"
  - "REPL_DEV_SERVER_GUIDANCE_NOTE"
-->

How scripts run: your scripts run in one persistent VM and start in the order you send them; a script starts when the one before it ends or has run for about ${MATH_OBJECT.round(GET_REPL_DETACH_TIMEOUT_MS_FN()/1000)} s. A script still running by then is `detached`: it keeps running beside the scripts after it, and they share variables. So put steps that depend on each other in one script, or send the second script only after the first one's outcome has come back. A `REPL` call only dispatches its script and returns `(dispatched #N)` at once. A receipt means the script is queued or running, so sending it again would run it twice. If a `${REPL_TOOL_NAME}` call returns its script's output instead, calls in this session run until their script ends, so await everything a script starts: a call that isn't awaited may not run, or may not run to its end.

How output arrives: after your reply's tool calls, if a script you sent in it is still running, the harness waits before continuing, until the script ends or something else arrives, such as a message from the user; things that arrive close together come together. What arrived then comes back in the `${POLL_TOOL_NAME}` result of your reply, in the order it arrived: the script's ${IS_REPL_JSON_EVENT_FORMAT_ENABLED?'`<event kind="repl-eval">` (one JSON object: `eval` is the script's number, with its `log` lines and its `result` or `error`)':'`<event kind="repl-eval" eval="N">` (its `<log>` lines and its `<result>` or `<error>`)'}, other events, and an `<event kind="repl-status">` ${IS_REPL_JSON_EVENT_FORMAT_ENABLED?"element":"line"} naming any script still running. A message the user sent follows the tool results as the user's own text. You don't need to call `${POLL_TOOL_NAME}` after a `REPL` call. Output a script logs after it has ended arrives the same way, as late output under its number.

So waiting inside a script costs you no turns and keeps no one waiting on you: anything addressed to you ends the wait within a few seconds. Put all the work this turn can do into one script, including awaiting a build or a test run and acting on its exit code, and come back when the next step needs your judgment about a result. A long command that a script awaits runs until it ends or reaches its timeout (10 minutes if you gave it none), when ${ARE_BACKGROUND_SHELLS_DISABLED?"it is stopped (background tasks are off in this session, so what the note on `$` says about the background does not apply)":"it moves to the background (see `$`)"}.${REPL_DEV_SERVER_GUIDANCE_NOTE} To let a build run while you do other things, start it without awaiting it, log its result and end the script on another value (`const build = $`npm run build`.nothrow().then(r => self.log(r.exitCode, preview(r))); 'started'`).

Waiting at other times: `${POLL_TOOL_NAME}` waits until a script ends or an event arrives, and says what is still running. When nothing needs doing, ending your turn works too: results start your next turn when they land.

### repl-persistent-helper-interface

<!--
name: "Tool Description: REPL persistent helper interface"
description: "Describes the persistent JavaScript helper interface, batching costs, returned and logged output, asynchronous execution and generated helper and tool declarations"
ccVersion: "2.1.331"
variables:
  - "REPL_TOOL_ACCESS_GUIDANCE_BLOCK"
  - "REPL_CALL_COST_GUIDANCE"
  - "REPL_OUTPUT_TRUNCATION_NOTE"
  - "REPL_HTML_ESCAPING_NOTE"
  - "REPL_IMAGE_AND_PDF_READ_GUIDANCE"
  - "REPL_OUTPUT_DELIVERY_GUIDANCE_BLOCK"
  - "REPL_PERMISSION_MODE_TIMEOUT_NOTE"
  - "REPL_BATCHED_OPERATIONS_EXAMPLE"
  - "BUILD_REPL_HELPER_DECLARATIONS_FN"
  - "FORMAT_REPL_TOOL_TYPE_DECLARATIONS_FN"
  - "GET_REPL_TOOL_SCHEMAS_FN"
  - "AVAILABLE_TOOLS"
  - "TOOL_PERMISSION_CONTEXT"
  - "PRIMITIVE_TOOL_GRANT"
  - "MODEL_ID"
  - "GIT_WORKFLOW_GUIDANCE_BLOCK"
-->

${REPL_TOOL_ACCESS_GUIDANCE_BLOCK}

The REPL is one persistent JavaScript context: variables and functions you define in one call are there in the next, so keep results in variables (`const out = await $`…`.text()`) instead of re-reading a file or re-running a command whose output you already hold. Those variables last between calls, but not across a restart, a resume, a fork or a wake: the first result after one of those says so. Top-level `await` works. There is no `import`, `require` or `process`: the context is sealed, and the globals below are how it reaches the machine. The REPL language is always JavaScript, whatever the codebase is written in — run the codebase's own tools (pytest, cargo, go test, …) with `$`.

${REPL_CALL_COST_GUIDANCE}

A script's output is its last expression's value plus anything it `self.log(...)`s along the way. What it returns is added to your context and stays there; the value itself stays in the REPL whether you return it or not. So return what you want to read now, and keep the rest in variables to slice or search later.${REPL_OUTPUT_TRUNCATION_NOTE}${REPL_HTML_ESCAPING_NOTE} Promise values inside a returned object are awaited for you (`({status: $`git status`, branches: $`git branch`})` needs no awaits); a promise used inline — concatenated, interpolated, passed to another call — needs `await`. `console.*` goes to a bounded in-memory ring rather than into your context; `console.tail(n)` reads it back.${REPL_IMAGE_AND_PDF_READ_GUIDANCE}

To keep a long output out of your context, return `preview(out)` or `preview(out, 2000)` instead of the output itself: it gives the first characters, and when `out` is an awaited `$` result (not its `.text()` string) whose output the shell tool saved to a file, it starts with the output's size and the file's path.
${REPL_OUTPUT_DELIVERY_GUIDANCE_BLOCK}${REPL_PERMISSION_MODE_TIMEOUT_NOTE}
${REPL_BATCHED_OPERATIONS_EXAMPLE}## Declarations
${await BUILD_REPL_HELPER_DECLARATIONS_FN({agent:V,isBash:g,asyncLane:C,mcpThrows:m,tools:FORMAT_REPL_TOOL_TYPE_DECLARATIONS_FN(await GET_REPL_TOOL_SCHEMAS_FN(AVAILABLE_TOOLS,TOOL_PERMISSION_CONTEXT,PRIMITIVE_TOOL_GRANT,MODEL_ID)),unavailable:j})}
${GIT_WORKFLOW_GUIDANCE_BLOCK?`
${GIT_WORKFLOW_GUIDANCE_BLOCK}
`:""}

### repl-script-and-shell-timeouts

<!--
name: "Tool Description: REPL script and shell timeouts"
description: "Explains the synchronous script lifetime, the shorter timeout needed for long shell commands and how timed-out commands may continue as background tasks"
ccVersion: "2.1.330"
variables:
  - "GET_REPL_SCRIPT_TIMEOUT_MS_FN"
-->
A script is stopped ${GET_REPL_SCRIPT_TIMEOUT_MS_FN(!1)} ms after it starts, not counting the time spent waiting on permission prompts, and a command still running then is stopped too and its output is lost. So give a long command a timeout that ends well before that. At its own timeout a command moves to the background and keeps running (one that starts with sleep is stopped instead, and so is every command if background tasks are disabled): the await resolves without throwing, with exitCode null, and running names the task and the file its output streams to, so read that file instead of running the command again.

### repl

<!--
name: "Tool Description: REPL"
description: "Describes the REPL tool, a JavaScript programming interface for looping, branching, and composing Claude Code tool calls as async functions"
ccVersion: "2.1.318"
variables:
  - "SHELL_TOOL_NAME"
  - "IS_MCP_TOOL_ERROR_THROW_ENABLED"
  - "IS_BASH_ENV"
-->

REPL is your programming interface to Claude Code's tools. Use it to loop, branch, and compose tool calls with code.

## How to Use

Write JavaScript that calls tools as async functions:
```javascript
const { filenames } = await Glob({ pattern: 'src/**/*.ts' })
for (const f of filenames) {
  const { file } = await Read({ file_path: f })
  if (file.content.includes('oldName')) {
    await Edit({ file_path: f, old_string: 'oldName', new_string: 'newName', replace_all: true })
  }
}
```

**IMPORTANT: Batch ALL operations into ONE REPL call.** Don't make multiple separate REPL calls - write a complete script that does everything.

## Available Tools

All tools work as async functions: `Read`, `Write`, `Edit`, `Glob`, `Grep`, `${SHELL_TOOL_NAME}`, etc. MCP tools are callable by their full name (e.g. `await mcp__slack__slack_send_message({...})`).${IS_MCP_TOOL_ERROR_THROW_ENABLED?" Built-in tools resolve with `{error: string}` on failure; MCP tool calls THROW on failure — catch only where you can genuinely proceed without the result, and never treat a caught failure as success.":""}

```javascript
const { filenames } = await Glob({ pattern: '*.ts' })
const { file } = await Read({ file_path: 'config.json' })
await Edit({ file_path: 'foo.ts', old_string: 'old', new_string: 'new' })
const { stdout } = await ${SHELL_TOOL_NAME}({ command: 'git status' })
```

## Tips
- `import`/`require` don't work here — the vm context is sealed. For filesystem access use `Read`/`Write`/`Glob`; for shell use `${SHELL_TOOL_NAME}`.
- Use `Promise.all()` for parallel operations
- Variables persist across REPL calls
- Last expression is returned as the result
- ${IS_BASH_ENV?`Don't write a temp file just to feed a shell command — pipe via heredoc: `await ${SHELL_TOOL_NAME}({command: "git commit -F - <<'EOF'\n"+msg+"\nEOF"})`. Generic temp paths get clobbered by parallel agents.`:`For PowerShell, quote by doubling single quotes: `"'"+s.replaceAll("'", "''")+"'"`; for multi-line input use a here-string `@'\n...\n'@` (closing `'@` at column 0).`}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
