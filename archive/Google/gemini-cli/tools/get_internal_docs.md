---
tool: get_internal_docs
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/get-internal-docs.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `get_internal_docs`

## 1. Description（模型可见描述）

Returns the content of Gemini CLI internal documentation files. If no path is provided, returns a list of all available documentation paths.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | No | `-` | The relative path to the documentation file (e.g., 'cli/commands.md'). If omitted, lists all available documentation. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "path": {
      "description": "The relative path to the documentation file (e.g., 'cli/commands.md'). If omitted, lists all available documentation.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/get-internal-docs.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `get_internal_docs` captured under model `gemini-2.5-pro`.

- Snapshot variant `get_internal_docs` captured under model `gemini-3-pro-preview`.
