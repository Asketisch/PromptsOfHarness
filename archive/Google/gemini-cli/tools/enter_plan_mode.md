---
tool: enter_plan_mode
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/enter-plan-mode.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `enter_plan_mode`

## 1. Description（模型可见描述）

Switch to Plan Mode to safely research, design, and plan complex changes using read-only tools.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `reason` | `string` | No | `-` | Short reason explaining why you are entering plan mode. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "reason": {
      "description": "Short reason explaining why you are entering plan mode.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/enter-plan-mode.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `enter_plan_mode` captured under model `gemini-2.5-pro`.

- Snapshot variant `enter_plan_mode` captured under model `gemini-3-pro-preview`.
