---
tool: write_file
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/write-file.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `write_file`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (write_file)

Writes content to a specified file in the local filesystem.

      The user has the ability to modify `content`. If modified, this will be stated in the response.

### Model: `gemini-3-pro-preview` (write_file)

Writes the complete content to a file, automatically creating missing parent directories. Overwrites existing files. The user has the ability to modify 'content' before it is saved. Best for new or small files; use 'replace' for targeted edits to large files to minimize token usage and simplify reviews.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `content` | `string` | Yes | `-` | The complete content to write. Provide the full file; do not use placeholders like '// ... rest of code'. |
| `file_path` | `string` | Yes | `-` | Path to the file. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "description": "Writes content to a specified file in the local filesystem.

      The user has the ability to modify `content`. If modified, this will be stated in the response.",
  "name": "write_file",
  "parametersJsonSchema": {
    "properties": {
      "content": {
        "description": "The content to write to the file. Do not use omission placeholders like '(rest of methods ...)', '...', or 'unchanged code'; provide complete literal content.",
        "type": "string",
      },
      "file_path": {
        "description": "The path to the file to write to.",
        "type": "string",
      },
    },
    "required": [
      "file_path",
      "content",
    ],
    "type": "object",
  },
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/write-file.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `write_file` captured under model `gemini-2.5-pro`.

- Snapshot variant `write_file` captured under model `gemini-3-pro-preview`.
