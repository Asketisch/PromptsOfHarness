---
tool: muse_search
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_search`

## 1. Description（模型可见描述）

Search files with native ripgrep semantics. Results are confined by the current filesystem policy and emitted through tool output. Prefer this tool over shelling out to `rg`, `find`, or `grep -r` via bash: it is policy-confined, output-bounded, and watchdog-bounded, so it cannot fan out into runaway background processes over a large tree.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `binary` | `string (`skip`, `text`)` | No | `-` | Skip binary files or search them as text. Defaults to skip. |
| `case_sensitive` | `boolean` | No | `-` | Force case-sensitive or case-insensitive matching. |
| `context_after` | `integer` | No | `-` | Number of context lines to include after each match. |
| `context_before` | `integer` | No | `-` | Number of context lines to include before each match. |
| `follow_symlinks` | `boolean` | No | `-` | Follow symlinks whose canonical target is admitted by the current filesystem policy. |
| `glob` | `string` | No | `-` | Ripgrep-style include or exclude globs. Prefix a glob with ! to exclude it. To locate files by name, pass `**/<name>` here with `output_mode:"files_with_matches"` and a broad content pattern like regex `^`. |
| `hidden` | `boolean` | No | `-` | Include hidden files and directories. |
| `max_matches` | `integer` | No | `-` | Maximum matches to return before stopping early. Runtime caps still apply. |
| `mode` | `string (`regex`, `literal`)` | No | `-` | Interpret pattern as a regex or as literal text. Defaults to literal. |
| `no_ignore` | `boolean` | No | `-` | Disable ignore-file filtering while preserving runtime work limits. |
| `output_mode` | `string (`text`, `json`, `files_with_matches`, `content`)` | No | `-` | Accepted values: `text` (rg-like matching lines; default), `json` (JSON lines), `files_with_matches` (only file paths), or `content` (alias of `text`). Invalid-UTF-8 JSON rows use base64 `bytes`, not `text`. |
| `paths` | `string` | No | `-` | Files or directories to search. Omit paths to search the root. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them. |
| `pattern` | `string` | Yes | `-` | Regex or literal pattern to search for in file contents. File and directory names are never matched; to find files by name, use `glob` (a sibling parameter). |
| `smart_case` | `boolean` | No | `-` | Use smart-case matching when case_sensitive is not set. |
| `whole_line` | `boolean` | No | `-` | Only report matches that span an entire line. |
| `word` | `boolean` | No | `-` | Only report matches surrounded by word boundaries. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.search",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "binary": {
        "description": "Skip binary files or search them as text. Defaults to skip.",
        "enum": [
          "skip",
          "text"
        ],
        "type": "string"
      },
      "case_sensitive": {
        "description": "Force case-sensitive or case-insensitive matching.",
        "type": "boolean"
      },
      "context_after": {
        "description": "Number of context lines to include after each match.",
        "minimum": 0,
        "type": "integer"
      },
      "context_before": {
        "description": "Number of context lines to include before each match.",
        "minimum": 0,
        "type": "integer"
      },
      "follow_symlinks": {
        "description": "Follow symlinks whose canonical target is admitted by the current filesystem policy.",
        "type": "boolean"
      },
      "glob": {
        "description": "Ripgrep-style include or exclude globs. Prefix a glob with ! to exclude it. To locate files by name, pass `**/<name>` here with `output_mode:"files_with_matches"` and a broad content pattern like regex `^`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "hidden": {
        "description": "Include hidden files and directories.",
        "type": "boolean"
      },
      "max_matches": {
        "description": "Maximum matches to return before stopping early. Runtime caps still apply.",
        "minimum": 1,
        "type": "integer"
      },
      "mode": {
        "description": "Interpret pattern as a regex or as literal text. Defaults to literal.",
        "enum": [
          "regex",
          "literal"
        ],
        "type": "string"
      },
      "no_ignore": {
        "description": "Disable ignore-file filtering while preserving runtime work limits.",
        "type": "boolean"
      },
      "output_mode": {
        "description": "Accepted values: `text` (rg-like matching lines; default), `json` (JSON lines), `files_with_matches` (only file paths), or `content` (alias of `text`). Invalid-UTF-8 JSON rows use base64 `bytes`, not `text`.",
        "enum": [
          "text",
          "json",
          "files_with_matches",
          "content"
        ],
        "type": "string"
      },
      "paths": {
        "description": "Files or directories to search. Omit paths to search the root. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pattern": {
        "description": "Regex or literal pattern to search for in file contents. File and directory names are never matched; to find files by name, use `glob` (a sibling parameter).",
        "type": "string"
      },
      "smart_case": {
        "description": "Use smart-case matching when case_sensitive is not set.",
        "type": "boolean"
      },
      "whole_line": {
        "description": "Only report matches that span an entire line.",
        "type": "boolean"
      },
      "word": {
        "description": "Only report matches surrounded by word boundaries.",
        "type": "boolean"
      }
    },
    "required": [
      "pattern"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
