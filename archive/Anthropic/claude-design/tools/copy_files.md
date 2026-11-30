---
tool: copy_files
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `copy_files`

## 1. Description（模型可见描述）

Copy one or more files/folders to new locations. Each src can be a file or folder (folders copy recursively). Can also copy from other projects into the current project.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `files` | `array` | Yes | `-` | List of copy operations |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "copy_files",
  "parameters": {
    "properties": {
      "files": {
        "description": "List of copy operations",
        "items": {
          "properties": {
            "asset": {
              "description": "Asset name to register the dest under. Omit to inherit from src (same-project only), or pass empty string to skip.",
              "type": "string"
            },
            "dest": {
              "description": "Destination path relative to project root",
              "type": "string"
            },
            "move": {
              "description": "If true, delete source after copying (ignored for cross-project sources). Default: false",
              "type": "boolean"
            },
            "src": {
              "description": "Source path (relative to project root, or /projects/<projectId>/<path> to copy from another project — requires view access)",
              "type": "string"
            }
          },
          "required": [
            "src",
            "dest"
          ],
          "type": "object"
        },
        "type": "array"
      }
    },
    "required": [
      "files"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
