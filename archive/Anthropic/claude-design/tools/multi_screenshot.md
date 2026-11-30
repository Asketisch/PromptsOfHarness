---
tool: multi_screenshot
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `multi_screenshot`

## 1. Description（模型可见描述）

Take multiple screenshots of the current preview (via html-to-image), running a JS snippet before each capture. ALWAYS prefer one multi_screenshot call over several single screenshot calls when inspecting more than one state (different slides, UI states, scroll positions) — each separate call costs a full round-trip. Max 12 steps per call.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | The path of the HTML file currently shown in the preview |
| `steps` | `array` | Yes | `-` | Array of capture steps |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "multi_screenshot",
  "parameters": {
    "properties": {
      "path": {
        "description": "The path of the HTML file currently shown in the preview",
        "type": "string"
      },
      "steps": {
        "description": "Array of capture steps",
        "items": {
          "properties": {
            "code": {
              "description": "JavaScript to execute in the preview before capturing. Never clear or remove localStorage/sessionStorage/indexedDB entries — storage is shared with the user's live view and may hold their work.",
              "type": "string"
            },
            "delay": {
              "description": "Milliseconds to wait after running the code before capturing. Default: 200. Layout, fonts, and image readiness are detected automatically; set this only to wait for a CSS transition or animation to reach a specific frame.",
              "type": "number"
            }
          },
          "required": [
            "code"
          ],
          "type": "object"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "steps"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
