---
tool: mcp__cua-driver-mcp__screenshot
harness: deepseek-harness
source_path: snapshots/session/computer-use-cua-driver-mcp/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `mcp__cua-driver-mcp__screenshot`

## 1. Description（模型可见描述）

Capture the selected display.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `display` | `integer` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "display": {
      "type": "integer",
      "minimum": 0
    }
  },
  "required": [
    "display"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/computer-use-cua-driver-mcp/tool-schemas.expected.json`.
