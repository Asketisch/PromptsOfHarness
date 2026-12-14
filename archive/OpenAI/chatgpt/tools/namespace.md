---
tool: namespace
harness: chatgpt
source_path: OpenAI/tools/namespace-tool.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `namespace`

## 1. Description（模型可见描述）

# Tools

Tools are grouped by namespace where each namespace has one or more tools defined. By default, the input for each tool call is a JSON object. If the tool schema has the word 'FREEFORM' input type, you should strictly follow the function description and instructions for the input format. It should not be JSON unless explicitly instructed by the function description or system/developer instructions.

## Namespace: city_tools

### Target channel: commentary

### Tool definitions

**get_weather**

```ts
// Get the weather for a city.
type get_weather = (_: {
  // City name.
  city: string,
}) => any;
```

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
