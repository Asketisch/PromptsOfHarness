---
tool: mcp__playwright-mcp__browser_take_screenshot
harness: deepseek-harness
source_path: snapshots/session/browser-use-playwright-mcp/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `mcp__playwright-mcp__browser_take_screenshot`

## 1. Description（模型可见描述）

Take a screenshot of the current page. You can't perform actions based on the screenshot, use browser_snapshot for actions.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `element` | `string` | No | `-` | Human-readable element description used to obtain permission to interact with the element |
| `target` | `string` | No | `-` | Exact target element reference from the page snapshot, or a unique element selector |
| `type` | `string (`png`, `jpeg`, `webp`)` | No | `-` | Image format for the screenshot. If unset, inferred from the filename extension, otherwise png. |
| `filename` | `string` | No | `-` | File name to save the screenshot to. Defaults to `page-{timestamp}.{png\|jpeg\|webp}` if not specified. Prefer relative file names to stay within the output directory. |
| `fullPage` | `boolean` | No | `-` | When true, takes a screenshot of the full scrollable page, instead of the currently visible viewport. Cannot be used with element screenshots. |
| `scale` | `string (`css`, `device`)` | Yes | `"css"` | Image resolution scale. "css" produces a screenshot sized in CSS pixels (smaller, consistent across devices). "device" produces a high-resolution screenshot using device pixels (larger, accounts for the device pixel ratio). Default is css. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "element": {
      "description": "Human-readable element description used to obtain permission to interact with the element",
      "type": "string"
    },
    "target": {
      "description": "Exact target element reference from the page snapshot, or a unique element selector",
      "type": "string"
    },
    "type": {
      "description": "Image format for the screenshot. If unset, inferred from the filename extension, otherwise png.",
      "type": "string",
      "enum": [
        "png",
        "jpeg",
        "webp"
      ]
    },
    "filename": {
      "description": "File name to save the screenshot to. Defaults to `page-{timestamp}.{png|jpeg|webp}` if not specified. Prefer relative file names to stay within the output directory.",
      "type": "string"
    },
    "fullPage": {
      "description": "When true, takes a screenshot of the full scrollable page, instead of the currently visible viewport. Cannot be used with element screenshots.",
      "type": "boolean"
    },
    "scale": {
      "default": "css",
      "description": "Image resolution scale. \"css\" produces a screenshot sized in CSS pixels (smaller, consistent across devices). \"device\" produces a high-resolution screenshot using device pixels (larger, accounts for the device pixel ratio). Default is css.",
      "type": "string",
      "enum": [
        "css",
        "device"
      ]
    }
  },
  "required": [
    "scale"
  ],
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/browser-use-playwright-mcp/tool-schemas.expected.json`.
