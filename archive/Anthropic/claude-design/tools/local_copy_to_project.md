---
tool: local_copy_to_project
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `local_copy_to_project`

## 1. Description（模型可见描述）

Copy files from the user's local mounted folder into the project. Only copies individual files, not entire folders. local_copy_to_project is for copying files that work AS-IS in this project's raw, bundler-less browser environment: assets and resources (icons, fonts, logos, images), json files, plain html files, css/token stylesheets, and — as the exception, not the rule — truly static js that runs without a build step. Do NOT copy .tsx/.jsx or other source that only works through a bundler: a copied component file cannot run here and just sits in the project as dead weight. To learn a component's structure and values, READ it with local_read and lift the exact values (hex codes, spacing scales, font stacks, radii) into the HTML you write. Copy the things the page will actually load; read the things you need to understand.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `files` | `array` | Yes | `-` | Files to copy: [{ src, dest }, ...] |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "local_copy_to_project",
  "parameters": {
    "properties": {
      "files": {
        "description": "Files to copy: [{ src, dest }, ...]",
        "items": {
          "properties": {
            "dest": {
              "description": "Destination path in project",
              "type": "string"
            },
            "src": {
              "description": "Source path in mounted folder (first segment is the mounted folder name)",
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
