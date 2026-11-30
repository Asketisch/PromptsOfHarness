---
tool: local_ls
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `local_ls`

## 1. Description（模型可见描述）

List files and directories in the user's local mounted folder(s) (via File System Access API). This reads from external directories the user attached — NOT the project. Start here to explore the folder structure before reaching for local_grep. Paths always start with the mounted folder name. Returns up to 200 results per call; use offset to paginate.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `depth` | `number` | No | `-` | Recursion depth (default 1) |
| `filter` | `string` | No | `-` | Regex filter on relative paths |
| `ignore_common_ignored_dirs` | `boolean` | No | `-` | Skip dot-prefixed directories and common ignored directories like node_modules, dist, build, etc. (default true) |
| `offset` | `number` | No | `-` | Pagination offset |
| `path` | `string` | Yes | `-` | Directory path. MUST start with the mounted folder name. Pass just the name (e.g. "my-app") to list its root; pass "my-app/src" for a subdirectory. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "local_ls",
  "parameters": {
    "properties": {
      "depth": {
        "description": "Recursion depth (default 1)",
        "type": "number"
      },
      "filter": {
        "description": "Regex filter on relative paths",
        "type": "string"
      },
      "ignore_common_ignored_dirs": {
        "description": "Skip dot-prefixed directories and common ignored directories like node_modules, dist, build, etc. (default true)",
        "type": "boolean"
      },
      "offset": {
        "description": "Pagination offset",
        "type": "number"
      },
      "path": {
        "description": "Directory path. MUST start with the mounted folder name. Pass just the name (e.g. "my-app") to list its root; pass "my-app/src" for a subdirectory.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
