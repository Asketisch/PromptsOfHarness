---
tool: fig_copy_files
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_copy_files`

## 1. Description（模型可见描述）

Copy files (SVGs, images, .jsx) from the mounted .fig virtual filesystem into the project. Files only, not directories.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `files` | `array` | Yes | `-` | Files to copy: [{ src, dest }, ...] |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_copy_files",
  "parameters": {
    "properties": {
      "files": {
        "description": "Files to copy: [{ src, dest }, ...]",
        "items": {
          "properties": {
            "dest": {
              "description": "Destination path in the project.",
              "type": "string"
            },
            "src": {
              "description": "Source path in the .fig VFS.",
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
