---
tool: tracker_create_task
harness: gemini-cli
source_path: packages/core/src/tools/trackerTools.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `tracker_create_task`

## 1. Description（模型可见描述）

### tracker_create_task

Dynamically built via `TRACKER_CREATE_TASK_DEFINITION.base.description!`.

### tracker_create_task

Dynamically built via `TRACKER_UPDATE_TASK_DEFINITION.base.description!`.

### tracker_create_task

Dynamically built via `TRACKER_GET_TASK_DEFINITION.base.description!`.

### tracker_create_task

Dynamically built via `TRACKER_LIST_TASKS_DEFINITION.base.description!`.

### tracker_create_task

Dynamically built via `TRACKER_ADD_DEPENDENCY_DEFINITION.base.description!`.

### tracker_create_task

Dynamically built via `TRACKER_VISUALIZE_DEFINITION.base.description!`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Edit`

- Tool Kind: `Kind.Read`

- Tool Kind: `Kind.Search`
