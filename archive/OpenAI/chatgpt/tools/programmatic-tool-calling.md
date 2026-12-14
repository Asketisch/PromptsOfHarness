---
tool: programmatic-tool-calling
harness: chatgpt
source_path: OpenAI/tools/programmatic-tool-calling-tool.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `programmatic-tool-calling`

## 1. Description（模型可见描述）

# Tools

Tools are grouped by namespace where each namespace has one or more tools defined. By default, the input for each tool call is a JSON object. If the tool schema has the word 'FREEFORM' input type, you should strictly follow the function description and instructions for the input format. It should not be JSON unless explicitly instructed by the function description or system/developer instructions.

## Namespace: functions

### Target channel: commentary

### Tool definitions

**exec**

```ts
// Run JavaScript code to orchestrate/compose tool calls.
// - Evaluates the provided JavaScript code in a fresh V8 isolate as an ECMAScript module with top-level `await` support.
// - All mounted tools are available on the global `tools` object, for example `await tools.resolve_city_alias({alias: "SF"})` for function tools or `await tools.run_sql("SELECT 1")` for freeform custom tools.
// - Tool names are exposed as normalized JavaScript identifiers. Namespaced tools are also available by nested path, for example `await tools.crm.lookup_customer({id: "cus_123"})`.
// - Tool methods take either a string or an object as their input argument, based on their declaration.
// - Mounted tools return either an object or a string, based on the description.
// - Runs raw JavaScript -- no Node, no file system, no network access, no console.
// - Accepts raw JavaScript source text, not JSON, quoted strings, or markdown code fences.
// - When the JS code is fully evaluated, the isolate's lifetime ends and unawaited promises are silently discarded.
// - If the `apply_patch` tool is enabled, call `await tools.apply_patch("*** Begin Patch\n...\n*** End Patch")` with the raw patch string.
// - MCP tools are mounted by server namespace, for example `await tools.mcp_weather_server.search({query: "SF"})`. Approval-required calls suspend execution until the user responds.
//
// - Global helpers:
// - `exit()`: Immediately ends the current script successfully (like an early return from the top level).
// - `text(value: string | number | boolean | undefined | null)`: Appends a text item. Non-string values are stringified with `JSON.stringify(...)` when possible.
// - `image(imageUrlOrItem: string | { image_url: string; detail?: "high" | "original" | null })`: Appends an image item. `image_url` can be an HTTPS URL or a base64-encoded `data:` URL.
// - `ALL_TOOLS`: metadata for the enabled mounted tools as `{ name, description }` entries.
// IMPORTANT: Do NOT call this tool in parallel with other tools.
type exec = (FREEFORM) => any;
```

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
