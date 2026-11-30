---
tool: migrations
harness: chatgpt
source_path: OpenAI/tool-advanced-memory.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - tool-advanced-memory
---

# `migrations`

## 1. Description（模型可见描述）

// This tool supports internal document migrations, such as upgrading legacy memory format.
// It is not intended for user-facing interactions and should never be invoked manually in a response.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
