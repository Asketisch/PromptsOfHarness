---
tool: snapshot_element
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `snapshot_element`

## 1. Description（模型可见描述）

Capture a PNG snapshot of one element in the user's live preview (the page must be showing — call show_to_user first). Pass a CSS selector and an optional scale. By default an export dialog offers the PNG to the user as a download; save_to_project_path writes it into the project instead.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `filename` | `string` | No | `-` | Download filename without extension. Default 'snapshot'. Ignored with save_to_project_path. |
| `save_to_project_path` | `string` | No | `-` | Optional project-relative path ending in .png (e.g. 'assets/hero.png') — write the PNG into the project instead of offering the download dialog. |
| `scale` | `number` | No | `-` | Resolution multiplier: 0.5, 1, 2, 3, or 4. Default 2. Oversized captures are clamped to the pixel budget (the result reports the real output size). |
| `selector` | `string` | Yes | `-` | CSS selector — the first match in the live preview is captured with its current rendered styling. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "snapshot_element",
  "parameters": {
    "properties": {
      "filename": {
        "description": "Download filename without extension. Default 'snapshot'. Ignored with save_to_project_path.",
        "type": "string"
      },
      "save_to_project_path": {
        "description": "Optional project-relative path ending in .png (e.g. 'assets/hero.png') — write the PNG into the project instead of offering the download dialog.",
        "type": "string"
      },
      "scale": {
        "description": "Resolution multiplier: 0.5, 1, 2, 3, or 4. Default 2. Oversized captures are clamped to the pixel budget (the result reports the real output size).",
        "type": "number"
      },
      "selector": {
        "description": "CSS selector — the first match in the live preview is captured with its current rendered styling.",
        "type": "string"
      }
    },
    "required": [
      "selector"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
