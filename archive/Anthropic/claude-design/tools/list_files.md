---
tool: list_files
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `list_files`

## 1. Description（模型可见描述）

List files and directories in a folder. Returns up to 200 results per call. If there are more, the output will tell you the total count and suggest using offset to paginate.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `depth` | `number` | No | `-` | How many levels deep to show (1 = direct children only). Default: 1 |
| `filter` | `string` | No | `-` | Regex pattern applied to relative paths of each entry |
| `offset` | `number` | No | `-` | Skip this many results for pagination. Default: 0 |
| `path` | `string` | No | `-` | Directory path relative to project root; omit to list the project root. Use /projects/<projectId> or /projects/<projectId>/<subpath> to list files in another project (read-only, requires view access). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "list_files",
  "parameters": {
    "properties": {
      "depth": {
        "description": "How many levels deep to show (1 = direct children only). Default: 1",
        "type": "number"
      },
      "filter": {
        "description": "Regex pattern applied to relative paths of each entry",
        "type": "string"
      },
      "offset": {
        "description": "Skip this many results for pagination. Default: 0",
        "type": "number"
      },
      "path": {
        "description": "Directory path relative to project root; omit to list the project root. Use /projects/<projectId> or /projects/<projectId>/<subpath> to list files in another project (read-only, requires view access).",
        "type": "string"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
