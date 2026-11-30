---
tool: list_mcp_resources
harness: gemini-cli
source_path: packages/core/src/tools/list-mcp-resources.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `list_mcp_resources`

## 1. Description（模型可见描述）

Dynamically built via `LIST_MCP_RESOURCES_DEFINITION.base.description!`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Search`
