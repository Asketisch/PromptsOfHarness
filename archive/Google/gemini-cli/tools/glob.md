---
tool: glob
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

# `glob`

## 1. Description（模型可见描述）

Efficiently finds files matching specific glob patterns (e.g., `src/**/*.ts`, `**/*.md`), returning absolute paths sorted by modification time (newest first). Ideal for quickly locating files based on their name or path structure, especially in large codebases.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `case_sensitive` | `boolean` | No | `-` | Optional: Whether the search should be case-sensitive. Defaults to false. |
| `dir_path` | `string` | No | `-` | Optional: The absolute path to the directory to search within. If omitted, searches the root directory. |
| `pattern` | `string` | Yes | `-` | The glob pattern to match against (e.g., '**/*.py', 'docs/*.md'). |
| `respect_gemini_ignore` | `boolean` | No | `-` | Optional: Whether to respect .geminiignore patterns when finding files. Defaults to true. |
| `respect_git_ignore` | `boolean` | No | `-` | Optional: Whether to respect .gitignore patterns when finding files. Only available in git repositories. Defaults to true. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "case_sensitive": {
      "description": "Optional: Whether the search should be case-sensitive. Defaults to false.",
      "type": "boolean"
    },
    "dir_path": {
      "description": "Optional: The absolute path to the directory to search within. If omitted, searches the root directory.",
      "type": "string"
    },
    "pattern": {
      "description": "The glob pattern to match against (e.g., '**/*.py', 'docs/*.md').",
      "type": "string"
    },
    "respect_gemini_ignore": {
      "description": "Optional: Whether to respect .geminiignore patterns when finding files. Defaults to true.",
      "type": "boolean"
    },
    "respect_git_ignore": {
      "description": "Optional: Whether to respect .gitignore patterns when finding files. Only available in git repositories. Defaults to true.",
      "type": "boolean"
    }
  },
  "required": [
    "pattern"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/get-internal-docs.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `glob` captured under model `gemini-2.5-pro`.

- Snapshot variant `glob` captured under model `gemini-3-pro-preview`.
