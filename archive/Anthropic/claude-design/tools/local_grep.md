---
tool: local_grep
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `local_grep`

## 1. Description（模型可见描述）

```text
Search file contents in the user's local mounted folder for a regex pattern (JavaScript/ECMAScript syntax). Case-insensitive. This searches the external directory — NOT the project. Prefer `local_ls` to explore the folder structure first and only use this when you need to search file contents. Skips dot-prefixed directories and node_modules. Enumerates up to 500 files under `path` and times out after 10s; on large folders, scope with a narrower `path` or a `filter` regex (e.g. "\.tsx?$"). Returns up to 200 matches per call, grouped by file: the path on its own line, then `  line: content` per match.
```

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `filter` | `string` | No | `-` | Case-insensitive regex on file paths (e.g. "\\.tsx?$"). Narrows which text files are searched; applied during traversal, before the 500-file cap. |
| `offset` | `number` | No | `-` | Pagination offset |
| `path` | `string` | No | `-` | Directory prefix to scope the search. MUST start with the mounted folder name. Required unless `paths` is provided. |
| `paths` | `string` | No | `-` | Specific file paths to search. If omitted, searches all text files under `path`. |
| `pattern` | `string` | Yes | `-` | Regex pattern to search for |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "local_grep",
  "parameters": {
    "properties": {
      "filter": {
        "description": "Case-insensitive regex on file paths (e.g. "\\.tsx?$"). Narrows which text files are searched; applied during traversal, before the 500-file cap.",
        "type": "string"
      },
      "offset": {
        "description": "Pagination offset",
        "type": "number"
      },
      "path": {
        "description": "Directory prefix to scope the search. MUST start with the mounted folder name. Required unless `paths` is provided.",
        "type": "string"
      },
      "paths": {
        "description": "Specific file paths to search. If omitted, searches all text files under `path`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pattern": {
        "description": "Regex pattern to search for",
        "type": "string"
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
