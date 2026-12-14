---
tool: Spreadsheet
harness: chatgpt
source_path: OpenAI/tools/code-interpreter-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - code-interpreter-tool
---

# `Spreadsheet`

## 1. Description（模型可见描述）

Call recalculate() before render() with artifact_tool to make sure calculated formulas are rendered.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
