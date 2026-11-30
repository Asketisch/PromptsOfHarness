---
tool: image_metadata
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `image_metadata`

## 1. Description（模型可见描述）

Read metadata from an image file: dimensions (width×height), format, whether the format supports transparency, whether any pixels are actually transparent (decodes and scans the alpha channel), and whether it is animated (with frame count for GIF/APNG/WebP). Supports PNG, GIF, JPEG, WebP, BMP, SVG.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Image file path relative to project root, or /projects/<projectId>/<path> for cross-project access |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "image_metadata",
  "parameters": {
    "properties": {
      "path": {
        "description": "Image file path relative to project root, or /projects/<projectId>/<path> for cross-project access",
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
