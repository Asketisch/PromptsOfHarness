---
tool: GenerateImage
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `GenerateImage`

## 1. Description（模型可见描述）

**Description:**

Generate an image file from a text description.

STRICT INVOCATION RULES (must follow):
- Only use this tool when the user explicitly asks for an image. Do not generate images "just to be helpful".
- Do not use this tool for data heavy visualizations such as charts, plots, tables.

General guidelines:
- Provide a concrete description first: subject(s), layout, style, colors, text (if any), and constraints.
- If the user requests an aspect ratio, set `aspect_ratio` to one of "1:1", "4:3", "3:4", "16:9", or "9:16".
- If the user provides reference images, include them in `reference_image_paths`.
- The generated image is saved to disk and is not shown to the user automatically; attach its returned `file://` URL with SendToUser (`images` on a `type: "text"` message, or `type: "attachment"` with `url`) to show it to the user.

Examples that should call this tool:
- user: "Generate an app icon for a note-taking app, minimal flat vector style." (explicitly requests an image asset)
- user: "Make a UI mockup of a settings screen with a dark mode toggle." (explicitly requests a UI mockup)
- user: "Generate an asset of a game character with a sword." (explicitly requests a visual asset)

Examples that should not call this tool:
- user: "Create a plan to refactor this module." (planning request; respond in text or mermaid diagram)
- user: "Generate a chart of sales and revenue using data.csv." (data visualization; generate via code)

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `aspect_ratio` | `string (`1:1`, `4:3`, `3:4`, `16:9`, `9:16`)` | No | `-` | Optional aspect ratio for the generated image. Supported values are "1:1", "4:3", "3:4", "16:9", and "9:16". |
| `description` | `string` | Yes | `-` | A detailed description of the image. |
| `filename` | `string` | No | `-` | Optional filename for the generated image (e.g., 'diagram.png'). Do not include a directory path - the tool automatically handles where to save and how to display the image. If not provided, a timestamped filename will be generated. |
| `reference_image_paths` | `string` | No | `-` | Optional array of file paths to reference images as additional inputs. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "aspect_ratio": {
      "description": "Optional aspect ratio for the generated image. Supported values are "1:1", "4:3", "3:4", "16:9", and "9:16".",
      "enum": [
        "1:1",
        "4:3",
        "3:4",
        "16:9",
        "9:16"
      ],
      "type": "string"
    },
    "description": {
      "description": "A detailed description of the image.",
      "type": "string"
    },
    "filename": {
      "description": "Optional filename for the generated image (e.g., 'diagram.png'). Do not include a directory path - the tool automatically handles where to save and how to display the image. If not provided, a timestamped filename will be generated.",
      "type": "string"
    },
    "reference_image_paths": {
      "description": "Optional array of file paths to reference images as additional inputs.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "description"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
