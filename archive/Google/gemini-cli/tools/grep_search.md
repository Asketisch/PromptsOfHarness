---
tool: grep_search
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/tool-registry.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `grep_search`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (grep_search)

Searches for a regular expression pattern within file contents. Max 100 matches.

### Model: `gemini-2.5-pro` (grep_search_ripgrep)

Searches for a regular expression pattern within file contents.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `dir_path` | `string` | No | `-` | Optional: The absolute path to the directory to search within. If omitted, searches the current working directory. |
| `exclude_pattern` | `string` | No | `-` | Optional: A regular expression pattern to exclude from the search results. If a line matches both the pattern and the exclude_pattern, it will be omitted. |
| `include_pattern` | `string` | No | `-` | Optional: A glob pattern to filter which files are searched (e.g., '*.js', '*.{ts,tsx}', 'src/**'). If omitted, searches all files (respecting potential global ignores). |
| `max_matches_per_file` | `integer` | No | `-` | Optional: Maximum number of matches to return per file. Use this to prevent being overwhelmed by repetitive matches in large files. |
| `names_only` | `boolean` | No | `-` | Optional: If true, only the file paths of the matches will be returned, without the line content or line numbers. This is useful for gathering a list of files. |
| `pattern` | `string` | Yes | `-` | The regular expression (regex) pattern to search for within file contents (e.g., 'function\s+myFunction', 'import\s+\{.*\}\s+from\s+.*'). |
| `total_max_matches` | `integer` | No | `-` | Optional: Maximum number of total matches to return. Use this to limit the overall size of the response. Defaults to 100 if omitted. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "dir_path": {
      "description": "Optional: The absolute path to the directory to search within. If omitted, searches the current working directory.",
      "type": "string"
    },
    "exclude_pattern": {
      "description": "Optional: A regular expression pattern to exclude from the search results. If a line matches both the pattern and the exclude_pattern, it will be omitted.",
      "type": "string"
    },
    "include_pattern": {
      "description": "Optional: A glob pattern to filter which files are searched (e.g., '*.js', '*.{ts,tsx}', 'src/**'). If omitted, searches all files (respecting potential global ignores).",
      "type": "string"
    },
    "max_matches_per_file": {
      "description": "Optional: Maximum number of matches to return per file. Use this to prevent being overwhelmed by repetitive matches in large files.",
      "minimum": 1,
      "type": "integer"
    },
    "names_only": {
      "description": "Optional: If true, only the file paths of the matches will be returned, without the line content or line numbers. This is useful for gathering a list of files.",
      "type": "boolean"
    },
    "pattern": {
      "description": "The regular expression (regex) pattern to search for within file contents (e.g., 'function\\s+myFunction', 'import\\s+\\{.*\\}\\s+from\\s+.*').",
      "type": "string"
    },
    "total_max_matches": {
      "description": "Optional: Maximum number of total matches to return. Use this to limit the overall size of the response. Defaults to 100 if omitted.",
      "minimum": 1,
      "type": "integer"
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
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/tool-registry.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `grep_search` captured under model `gemini-2.5-pro`.

- Snapshot variant `grep_search_ripgrep` captured under model `gemini-2.5-pro`.

- Snapshot variant `grep_search` captured under model `gemini-3-pro-preview`.
