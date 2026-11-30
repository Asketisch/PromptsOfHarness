---
tool: fig_screenshot
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_screenshot`

## 1. Description（模型可见描述）

Render a node from the mounted .fig and return a PNG. Use sparingly — see the attachment guidance.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `node_id` | `string` | Yes | `-` | Figma node id ("12:34" — see the // figma node: header in any .jsx) or a VFS directory path. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_screenshot",
  "parameters": {
    "properties": {
      "node_id": {
        "description": "Figma node id ("12:34" — see the // figma node: header in any .jsx) or a VFS directory path.",
        "type": "string"
      }
    },
    "required": [
      "node_id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
