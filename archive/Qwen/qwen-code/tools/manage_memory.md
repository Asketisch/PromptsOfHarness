---
tool: manage_memory
harness: qwen-code
source_path: packages/core/src/tools/manage-memory.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `manage_memory`

## 1. Description（模型可见描述）

Use only when the user asks to remember, update, or forget something. Never save information merely learned while doing another task. remember creates or updates; forget removes.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Edit`
