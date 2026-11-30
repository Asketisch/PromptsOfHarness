---
tool: super_inline_html
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `super_inline_html`

## 1. Description（模型可见描述）

Bundle an HTML file and all referenced assets into one self-contained offline file, written to the project (open with show_html or present for download).

The input HTML MUST contain a `<template id="__bundler_thumbnail">` holding a simple colorful-bg iconographic SVG preview (30% padding; an icon, glyph, or 1-2 letters) — the unpack splash and no-JS fallback.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `input_path` | `string` | Yes | `-` | Project-relative path to the source HTML file |
| `output_path` | `string` | Yes | `-` | Project-relative path for the bundled output file |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "super_inline_html",
  "parameters": {
    "properties": {
      "input_path": {
        "description": "Project-relative path to the source HTML file",
        "type": "string"
      },
      "output_path": {
        "description": "Project-relative path for the bundled output file",
        "type": "string"
      }
    },
    "required": [
      "input_path",
      "output_path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
