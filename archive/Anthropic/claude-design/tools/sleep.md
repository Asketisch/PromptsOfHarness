---
tool: sleep
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `sleep`

## 1. Description（模型可见描述）

Wait for a specified duration. Useful for letting animations, transitions, or async rendering settle before taking a screenshot or reading the DOM.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `seconds` | `number` | Yes | `-` | How long to wait (max 60). For most use cases 1–5 seconds is sufficient. DO NOT sleep proactively/defensively; many of your tools have reasonable built-in delays already; sleep only if something will not work without it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "sleep",
  "parameters": {
    "properties": {
      "seconds": {
        "description": "How long to wait (max 60). For most use cases 1–5 seconds is sufficient. DO NOT sleep proactively/defensively; many of your tools have reasonable built-in delays already; sleep only if something will not work without it.",
        "type": "number"
      }
    },
    "required": [
      "seconds"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
