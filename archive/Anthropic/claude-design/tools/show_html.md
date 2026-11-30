---
tool: show_html
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `show_html`

## 1. Description（模型可见描述）

Renders an HTML file in YOUR preview iframe. To see what rendered, pass `screenshot: true` in this same call — the screenshot comes back inline with this result. Calling save_screenshot afterwards just to look at the page is redundant: it re-captures the same page one model-iteration later. Reserve save_screenshot for when you need image files on disk, in-memory Blobs, or JS-driven multi-state captures. Use get_webview_logs to inspect console/rendering errors. The user's tab bar is not affected — call show_to_user when you want to surface a file in their view.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | File path relative to project root |
| `screenshot` | `boolean` | No | `-` | Capture the rendered page after it loads and return the screenshot inline in this result. Set true whenever you'll want to see the output — do not call show_html and then save_screenshot to look at the same page. Default: false. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "show_html",
  "parameters": {
    "properties": {
      "path": {
        "description": "File path relative to project root",
        "type": "string"
      },
      "screenshot": {
        "description": "Capture the rendered page after it loads and return the screenshot inline in this result. Set true whenever you'll want to see the output — do not call show_html and then save_screenshot to look at the same page. Default: false.",
        "type": "boolean"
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
