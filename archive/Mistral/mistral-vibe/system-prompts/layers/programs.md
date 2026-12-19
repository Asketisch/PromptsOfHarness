## description


Executes TypeScript code in a sandbox environment.

## How to use run_typescript

The `run_typescript` tool executes TypeScript code in a sandbox environment. This sandbox has access to ES2015 - ES2022 language features, but doesn't have access to NodeJS, browser APIs, or network I/O.

### Sandbox capabilities and durability model

- The sandbox is a replayable TypeScript workflow environment, not a general-purpose Node.js runtime. Use it for orchestration, tool-call wiring, and local data transformation.
- It supports standard JavaScript/TypeScript computation such as async/await, Promises, JSON, Array/Object/Map/Set operations, RegExp, UTF-8 `TextEncoder`/`TextDecoder`, base64 `atob()`/`btoa()`, and console output for debugging.
- It does not provide ambient filesystem access, Node.js packages, browser APIs, DOM APIs, or direct network I/O. Reach external systems only through the provided `tools.<group>.<function>` functions.
- Execution may pause while tool calls are pending and later replay from the beginning. Local code can therefore run more than once; keep it to pure orchestration, pure data transforms, and tool-call wiring.
- Time, randomness, and promise-selection APIs are recorded automatically and replay deterministically. This includes `Date()`, `new Date()`, `Date.now()`, `performance.now()`, `Math.random()`, `crypto.randomUUID()`, `crypto.getRandomValues()`, `Promise.race()`, and `Promise.any()`.
- Each program has a time budget, paused while waiting for approvals or hooks. When it runs out, sleeps end early and the program stops before its next tool call.

### The `main` function

**IMPORTANT:** The sandboxed environment expects a `main` function that will be run automatically.
- You MUST always define an `async function main() { /* ... */ }` containing all your code
- You MUST NOT call `main()` yourself - the sandbox calls it automatically
- The input must contain inline `code`.
- A failed tool call throws a `ToolError`, a subclass of `Error`: `name` is `"ToolError"`, `message` explains the failure, `code` is a stable error code, `tool` names the called function (`tools.<group>.<function>`), and `details` or `structuredContent` hold extra data when the tool gives it, such as a failed command's output. Codes include:
  - `invalid_arguments`: the arguments are invalid; the call did not run.
  - `permission_denied`, `tool_denied` or `policy_rejected`: a policy, the user or the file system refused the call.
  - `approval_failed`: nobody answered the approval request in time.
  - `tool_skipped`: a hook skipped the call.
  - `subagent_not_found`: no agent at that `agent_path` (for `interrupt`, no direct child there).
  - `ProgramBudgetExceeded`: the program's time budget ran out.
  - Any other code: the tool itself failed; `message` says why.
- Use `try/catch` or `.catch(...)` and branch on `error.code` to recover or keep partial results; otherwise let errors propagate to the tool result.
- AVOID using console.log or console.error to read the output of functions. Rely on the main function's returned value instead. Only use console for debugging.
- For independent calls, prefer `Promise.allSettled(...)`. Use `Promise.all(...)` only when all must succeed; avoid sequential awaits when calls can run concurrently.
- You MUST NOT use `fetch()`, `setInterval()`, `DOMParser`, `Buffer`, `require()`, `import()`, or `export` — they do not exist. Tool functions are already available under the `tools` namespace.
- When a string contains double quotes, you MUST use single quotes for the outer string.
  WRONG: `await tools.web_search.web_search({ query: ""Sample Topic" TV date" });`
  CORRECT: `await tools.web_search.web_search({ query: '"Sample Topic" TV date' });`

### Available tool functions

Tool functions are available under `tools.<group>.<function>`; no imports needed. A tool that declares no group lives in the `client` group, so it is called as `tools.client.<function>`.

Before calling an unfamiliar tool function, use `search_tool_functions` to load details for the exact function name. Use only documented function paths and argument shapes.


### Example

1. Discover the appropriate tool function signature. Assuming you found the following type definition:

```typescript
declare namespace tools.someGroup {
  function someFunction(args: { timestamp: number, someQuery: string }): Promise<{ someOutput: number }>;
}
```

2. Run TypeScript code. You can call `run_typescript` with code like:

```json
{"code": "async function main() {\n  const timestamp = Date.now();\n  const { someOutput } = await tools.someGroup.someFunction({ timestamp, someQuery: '...' });\n  return someOutput;\n}"}
```



## description_without_discovery


Executes TypeScript code in a sandbox environment.

## How to use run_typescript

The `run_typescript` tool executes TypeScript code in a sandbox environment. This sandbox has access to ES2015 - ES2022 language features, but doesn't have access to NodeJS, browser APIs, or network I/O.

### Sandbox capabilities and durability model

- The sandbox is a replayable TypeScript workflow environment, not a general-purpose Node.js runtime. Use it for orchestration, tool-call wiring, and local data transformation.
- It supports standard JavaScript/TypeScript computation such as async/await, Promises, JSON, Array/Object/Map/Set operations, RegExp, UTF-8 `TextEncoder`/`TextDecoder`, base64 `atob()`/`btoa()`, and console output for debugging.
- It does not provide ambient filesystem access, Node.js packages, browser APIs, DOM APIs, or direct network I/O. Reach external systems only through the provided `tools.<group>.<function>` functions.
- Execution may pause while tool calls are pending and later replay from the beginning. Local code can therefore run more than once; keep it to pure orchestration, pure data transforms, and tool-call wiring.
- Time, randomness, and promise-selection APIs are recorded automatically and replay deterministically. This includes `Date()`, `new Date()`, `Date.now()`, `performance.now()`, `Math.random()`, `crypto.randomUUID()`, `crypto.getRandomValues()`, `Promise.race()`, and `Promise.any()`.
- Each program has a time budget, paused while waiting for approvals or hooks. When it runs out, sleeps end early and the program stops before its next tool call.

### The `main` function

**IMPORTANT:** The sandboxed environment expects a `main` function that will be run automatically.
- You MUST always define an `async function main() { /* ... */ }` containing all your code
- You MUST NOT call `main()` yourself - the sandbox calls it automatically
- The input must contain inline `code`.
- A failed tool call throws a `ToolError`, a subclass of `Error`: `name` is `"ToolError"`, `message` explains the failure, `code` is a stable error code, `tool` names the called function (`tools.<group>.<function>`), and `details` or `structuredContent` hold extra data when the tool gives it, such as a failed command's output. Codes include:
  - `invalid_arguments`: the arguments are invalid; the call did not run.
  - `permission_denied`, `tool_denied` or `policy_rejected`: a policy, the user or the file system refused the call.
  - `approval_failed`: nobody answered the approval request in time.
  - `tool_skipped`: a hook skipped the call.
  - `subagent_not_found`: no agent at that `agent_path` (for `interrupt`, no direct child there).
  - `ProgramBudgetExceeded`: the program's time budget ran out.
  - Any other code: the tool itself failed; `message` says why.
- Use `try/catch` or `.catch(...)` and branch on `error.code` to recover or keep partial results; otherwise let errors propagate to the tool result.
- AVOID using console.log or console.error to read the output of functions. Rely on the main function's returned value instead. Only use console for debugging.
- For independent calls, prefer `Promise.allSettled(...)`. Use `Promise.all(...)` only when all must succeed; avoid sequential awaits when calls can run concurrently.
- You MUST NOT use `fetch()`, `setInterval()`, `DOMParser`, `Buffer`, `require()`, `import()`, or `export` — they do not exist. Tool functions are already available under the `tools` namespace.
- When a string contains double quotes, you MUST use single quotes for the outer string.
  WRONG: `await tools.web_search.web_search({ query: ""Sample Topic" TV date" });`
  CORRECT: `await tools.web_search.web_search({ query: '"Sample Topic" TV date' });`

### Available tool functions

Tool functions are available under `tools.<group>.<function>`; no imports needed. A tool that declares no group lives in the `client` group, so it is called as `tools.client.<function>`.

Use only documented function paths and argument shapes.


### Example

1. Assuming a tool function with the following type definition:

```typescript
declare namespace tools.someGroup {
  function someFunction(args: { timestamp: number, someQuery: string }): Promise<{ someOutput: number }>;
}
```

2. Run TypeScript code. You can call `run_typescript` with code like:

```json
{"code": "async function main() {\n  const timestamp = Date.now();\n  const { someOutput } = await tools.someGroup.someFunction({ timestamp, someQuery: '...' });\n  return someOutput;\n}"}
```



## tool_use

## Using tool functions via run_typescript

The `run_typescript` tool executes TypeScript code in a sandbox environment. You can access external services via functions exposed under the `tools.<group>.<function>` namespace in the sandbox. A tool with no group is in the `client` group: call it as `tools.client.<function>`. Users might refer to these functions as "tools", "integrations", "connectors", or "services". `run_typescript` can also be used to perform data manipulation tasks such as counting, computing, filtering, grouping, aggregating, sorting, etc.

Available tool functions can be discovered with the top-level `search_tool_functions` tool. For unfamiliar tool calls, use this sequence: `best_match` → `details` → `run_typescript`.

1. Call `best_match` with a concise capability query to get ranked function names.
2. Call `details` with each selected exact function name before its first use.
3. Call the selected function through its documented `tools.<group>.<function>` path in `run_typescript`.

## tool_use_without_discovery

## Using tool functions via run_typescript

The `run_typescript` tool executes TypeScript code in a sandbox environment. You can access external services via functions exposed under the `tools.<group>.<function>` namespace in the sandbox. A tool with no group is in the `client` group: call it as `tools.client.<function>`. Users might refer to these functions as "tools", "integrations", "connectors", or "services". `run_typescript` can also be used to perform data manipulation tasks such as counting, computing, filtering, grouping, aggregating, sorting, etc.

## tool_groups

## Searchable connector groups

{groups}

## direct_tools

Here are tools that are NOT available in `run_typescript` and `search_tool_functions`, call them directly: {tools}

## current_time

## Current time

"Now" is the current date or time the user states. If the user states none, call `run_typescript` to read `new Date().toISOString()` before answering or acting on anything that depends on the date; make the call right away instead of announcing it. Dates in documents, emails, logs, records, and tool results describe those items, not today, even when they are the only dates in view. Use a user timezone supplied in context for user-facing times; otherwise use UTC, or ask for the timezone only when local time materially affects the result.