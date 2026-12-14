---
tool: prune_tool_result
harness: qwen-code
source_path: packages/core/src/tools/prune-tool-result.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `prune_tool_result`

## 1. Description（模型可见描述）

Replace a noisy or irrelevant tool result from the current turn with a concise one-line summary in model context while preserving the original output in the user-facing transcript. Only current-turn results from compactable tools are pruned so the cached prompt prefix of earlier turns stays intact.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
