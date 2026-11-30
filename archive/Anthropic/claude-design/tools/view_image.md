---
tool: view_image
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `view_image`

## 1. Description（模型可见描述）

Load an image file so you can see its contents. Works with project and cross-project files; auto-resized to fit 1000px.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Image file path relative to project root, or /projects/<projectId>/<path> to view an image from another project (requires view access) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "view_image",
  "parameters": {
    "properties": {
      "path": {
        "description": "Image file path relative to project root, or /projects/<projectId>/<path> to view an image from another project (requires view access)",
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
