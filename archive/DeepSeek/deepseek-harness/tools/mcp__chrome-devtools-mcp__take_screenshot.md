---
tool: mcp__chrome-devtools-mcp__take_screenshot
harness: deepseek-harness
source_path: snapshots/session/browser-use-chrome-devtools-mcp/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `mcp__chrome-devtools-mcp__take_screenshot`

## 1. Description（模型可见描述）

Take a screenshot of the page or element.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pageId` | `number` | Yes | `-` | Targets a specific page by ID. |
| `format` | `string (`png`, `jpeg`, `webp`)` | No | `"png"` | Type of format to save the screenshot as. Default is "png" |
| `quality` | `number` | No | `-` | Compression quality for JPEG and WebP formats (0-100). Higher values mean better quality but larger file sizes. Ignored for PNG format. |
| `uid` | `string` | No | `-` | The uid of an element on the page from the page content snapshot. If omitted, takes a page screenshot. |
| `fullPage` | `boolean` | No | `-` | If set to true takes a screenshot of the full page instead of the currently visible viewport. Incompatible with uid. |
| `filePath` | `string` | No | `-` | The absolute path, or a path relative to the current working directory, to save the screenshot to instead of attaching it to the response. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "pageId": {
      "type": "number",
      "description": "Targets a specific page by ID."
    },
    "format": {
      "type": "string",
      "enum": [
        "png",
        "jpeg",
        "webp"
      ],
      "default": "png",
      "description": "Type of format to save the screenshot as. Default is \"png\""
    },
    "quality": {
      "type": "number",
      "minimum": 0,
      "maximum": 100,
      "description": "Compression quality for JPEG and WebP formats (0-100). Higher values mean better quality but larger file sizes. Ignored for PNG format."
    },
    "uid": {
      "type": "string",
      "description": "The uid of an element on the page from the page content snapshot. If omitted, takes a page screenshot."
    },
    "fullPage": {
      "type": "boolean",
      "description": "If set to true takes a screenshot of the full page instead of the currently visible viewport. Incompatible with uid."
    },
    "filePath": {
      "type": "string",
      "description": "The absolute path, or a path relative to the current working directory, to save the screenshot to instead of attaching it to the response."
    }
  },
  "required": [
    "pageId"
  ],
  "additionalProperties": true,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/browser-use-chrome-devtools-mcp/tool-schemas.expected.json`.
