---
tool: read_file
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/read-file.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `read_file`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (read_file)

Reads and returns the content of a specified file. If the file is large, the content will be truncated. The tool's response will clearly indicate if truncation has occurred and will provide details on how to read more of the file using the 'start_line' and 'end_line' parameters. Handles text, images (PNG, JPG, GIF, WEBP, SVG, BMP), audio files (MP3, WAV, AIFF, AAC, OGG, FLAC), and PDF files. For text files, it can read specific line ranges.

### Model: `gemini-3-pro-preview` (read_file)

Reads and returns the content of a specified file. To maintain context efficiency, you MUST use 'start_line' and 'end_line' for targeted, surgical reads of specific sections. For your safety, the tool will automatically truncate output exceeding 2000 lines, 2000 characters per line, or 20MB in size; however, triggering these limits is considered token-inefficient. Always retrieve only the minimum content necessary for your next step. Handles text, images (PNG, JPG, GIF, WEBP, SVG, BMP), audio files (MP3, WAV, AIFF, AAC, OGG, FLAC), and PDF files.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `end_line` | `integer` | No | `-` | Optional: The 1-based line number to end reading at (inclusive). |
| `file_path` | `string` | Yes | `-` | The path to the file to read. |
| `start_line` | `integer` | No | `-` | Optional: The 1-based line number to start reading from. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "end_line": {
      "description": "Optional: The 1-based line number to end reading at (inclusive).",
      "minimum": 1,
      "type": "integer"
    },
    "file_path": {
      "description": "The path to the file to read.",
      "type": "string"
    },
    "start_line": {
      "description": "Optional: The 1-based line number to start reading from.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "file_path"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/read-file.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `read_file` captured under model `gemini-2.5-pro`.

- Snapshot variant `read_file` captured under model `gemini-3-pro-preview`.
