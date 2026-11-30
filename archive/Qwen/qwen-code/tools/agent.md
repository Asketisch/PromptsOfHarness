---
tool: agent
harness: qwen-code
source_path: packages/core/src/tools/agent/agent.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `agent`

## 1. Description（模型可见描述）

${AGENT_DESCRIPTION_FIRST_LINE}

The Agent tool launches specialized agents (subprocesses) that autonomously handle complex tasks. Each agent type has specific capabilities and tools available to it.

Available agent types and the tools they have access to:

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Agent`
