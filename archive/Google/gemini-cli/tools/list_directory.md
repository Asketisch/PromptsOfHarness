---
tool: list_directory
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `list_directory`

## 1. Description（模型可见描述）

Lists the names of files and subdirectories directly within a specified directory path. Can optionally ignore entries matching provided glob patterns.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `dir_path` | `string` | Yes | `-` | The path to the directory to list |
| `file_filtering_options` | `object` | No | `-` | Optional: Whether to respect ignore patterns from .gitignore or .geminiignore |
| `ignore` | `array` | No | `-` | List of glob patterns to ignore |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "dir_path": {
      "description": "The path to the directory to list",
      "type": "string"
    },
    "file_filtering_options": {
      "description": "Optional: Whether to respect ignore patterns from .gitignore or .geminiignore",
      "properties": {
        "respect_gemini_ignore": {
          "description": "Optional: Whether to respect .geminiignore patterns when listing files. Defaults to true.",
          "type": "boolean"
        },
        "respect_git_ignore": {
          "description": "Optional: Whether to respect .gitignore patterns when listing files. Only available in git repositories. Defaults to true.",
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "ignore": {
      "description": "List of glob patterns to ignore",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "dir_path"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `list_directory` captured under model `gemini-2.5-pro`.

- Snapshot variant `list_directory` captured under model `gemini-3-pro-preview`.
