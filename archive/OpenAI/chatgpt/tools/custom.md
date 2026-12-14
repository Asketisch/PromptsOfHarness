---
tool: custom
harness: chatgpt
source_path: OpenAI/tools/custom-tool.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `custom`

## 1. Description（模型可见描述）

# Tools

Tools are grouped by namespace where each namespace has one or more tools defined. By default, the input for each tool call is a JSON object. If the tool schema has the word 'FREEFORM' input type, you should strictly follow the function description and instructions for the input format. It should not be JSON unless explicitly instructed by the function description or system/developer instructions.

## Namespace: functions

### Target channel: commentary

### Tool definitions

**run_sql**

```ts
// Run one SQL statement. The input is the raw SQL text, not JSON.
// IMPORTANT: Do NOT call this tool in parallel with other tools.
type run_sql = (FREEFORM) => any;
```

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
