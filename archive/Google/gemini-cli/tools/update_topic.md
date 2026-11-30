---
tool: update_topic
harness: gemini-cli
source_path: packages/core/src/tools/topicTool.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `update_topic`

## 1. Description（模型可见描述）

Dynamically built via `declaration.description ?? ''`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
