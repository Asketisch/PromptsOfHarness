---
tool: enter_plan_mode
harness: qwen-code
source_path: packages/core/src/tools/enterPlanMode.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `enter_plan_mode`

## 1. Description（模型可见描述）

Enter read-only plan mode to agree on an approach before making changes. Present the plan for approval with ${ToolNames.EXIT_PLAN_MODE}.

In default, auto-edit and auto, enter proactively when unresolved scope or competing approaches could cause substantial rework. If repeated questions reveal such a decision mid-task, pause further changes and plan the remaining work together.

Stay in the current mode for research, a request for a written plan alone, or a clear implementation path. Ask directly about a single missing detail. Respect a user's decision to skip or leave plan mode.

In any mode, honor an explicit request to switch to plan mode. In YOLO, only enter if the user explicitly requests or confirms the switch this turn.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
