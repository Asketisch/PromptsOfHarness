---
tool: grep_search_ripgrep
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-3-pro-preview
---

# `grep_search_ripgrep`

## 1. Description（模型可见描述）

Searches for a regular expression pattern within file contents. This tool is FAST and optimized, powered by ripgrep. PREFERRED over standard `run_shell_command(

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "description": "Searches for a regular expression pattern within file contents. This tool is FAST and optimized, powered by ripgrep. PREFERRED over standard `run_shell_command("grep ...")` due to better performance and automatic output limiting (defaults to 100 matches, but can be increased via `total_max_matches`).",
  "name": "grep_search",
  "parametersJsonSchema": {
    "properties": {
      "after": {
        "description": "Show this many lines after each match (equivalent to grep -A). Defaults to 0 if omitted.",
        "minimum": 0,
        "type": "integer",
      },
      "before": {
        "description": "Show this many lines before each match (equivalent to grep -B). Defaults to 0 if omitted.",
        "minimum": 0,
        "type": "integer",
      },
      "case_sensitive": {
        "description": "If true, search is case-sensitive. Defaults to false (ignore case) if omitted.",
        "type": "boolean",
      },
      "context": {
        "description": "Show this many lines of context around each match (equivalent to grep -C). Defaults to 0 if omitted.",
        "minimum": 0,
        "type": "integer",
      },
      "dir_path": {
        "description": "Directory or file to search. Directories are searched recursively. Relative paths are resolved against current working directory. Defaults to current working directory ('.') if omitted.",
        "type": "string",
      },
      "exclude_pattern": {
        "description": "Optional: A regular expression pattern to exclude from the search results. If a line matches both the pattern and the exclude_pattern, it will be omitted.",
        "type": "string",
      },
      "fixed_strings": {
        "description": "If true, treats the `pattern` as a literal string instead of a regular expression. Defaults to false (basic regex) if omitted.",
        "type": "boolean",
      },
      "include_pattern": {
        "description": "Glob pattern to filter files (e.g., '*.ts', 'src/**'). Recommended for large repositories to reduce noise. Defaults to all files if omitted.",
        "type": "string",
      },
      "max_matches_per_file": {
        "description": "Optional: Maximum number of matches to return per file. Use this to prevent being overwhelmed by repetitive matches in large files.",
        "minimum": 1,
        "type": "integer",
      },
      "names_only": {
        "description": "Optional: If true, only the file paths of the matches will be returned, without the line content or line numbers. This is useful for gathering a list of files.",
        "type": "boolean",
      },
      "no_ignore": {
        "description": "If true, searches all files including those usually ignored (like in .gitignore, build/, dist/, etc). Defaults to false if omitted.",
        "type": "boolean",
      },
      "pattern": {
        "description": "The pattern to search for. By default, treated as a Rust-flavored regular expression. Use '\\b' for precise symbol matching (e.g., '\\bMatchMe\\b').",
        "type": "string",
      },
      "total_max_matches": {
        "description": "Optional: Maximum number of total matches to return. Use this to limit the overall size of the response. Defaults to 100 if omitted.",
        "minimum": 1,
        "type": "integer",
      },
    },
    "required": [
      "pattern",
    ],
    "type": "object",
  },
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `grep_search_ripgrep` captured under model `gemini-3-pro-preview`.
