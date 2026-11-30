---
tool: cua_driver_native__get_window_state
harness: deepseek-harness
source_path: snapshots/session/computer-use-cua-driver-native/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `cua_driver_native__get_window_state`

## 1. Description（模型可见描述）

Capture a Cua Driver window screenshot.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pid` | `integer` | Yes | `-` |  |
| `window_id` | `integer` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "pid": {
      "type": "integer"
    },
    "window_id": {
      "type": "integer"
    }
  },
  "required": [
    "pid",
    "window_id"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/computer-use-cua-driver-native/tool-schemas.expected.json`.
