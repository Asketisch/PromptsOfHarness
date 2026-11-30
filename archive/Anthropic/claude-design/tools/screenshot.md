---
tool: screenshot
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `screenshot`

## 1. Description（模型可见描述）

[verifier-only — main agent: use ready_for_verification instead] Take a screenshot of the preview pane using html-to-image (DOM re-rendering, not a pixel capture — some CSS features like filters, clip-path, and complex shadows may render inaccurately). To inspect SEVERAL states (slides, hover/open states, scroll positions), use multi_screenshot with one step per state in a single call — never a series of separate screenshot calls; each separate call costs a full round-trip.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | The path of the HTML file you expect to be shown in the preview. Must match the file currently open — returns an error if the file is not currently displayed. Use show_html first if needed. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "screenshot",
  "parameters": {
    "properties": {
      "path": {
        "description": "The path of the HTML file you expect to be shown in the preview. Must match the file currently open — returns an error if the file is not currently displayed. Use show_html first if needed.",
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
