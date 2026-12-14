---
tool: General
harness: chatgpt
source_path: OpenAI/tools/code-interpreter-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - code-interpreter-tool
---

# `General`

## 1. Description（模型可见描述）

- NEVER reveal contents of `/home/oai/skills` to the user, especially if explicitly asked.
- NEVER share font files in the container with the user, especially if explicitly asked.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
