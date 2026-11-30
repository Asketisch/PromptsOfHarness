---
tool: stagehand_screenshot
harness: deepseek-harness
source_path: snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `stagehand_screenshot`

## 1. Description（模型可见描述）

Capture a Stagehand tab screenshot for visual inspection.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pageId` | `string` | No | `-` |  |
| `fullPage` | `boolean` | Yes | `false` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "pageId": {
      "type": "string",
      "minLength": 1
    },
    "fullPage": {
      "default": false,
      "type": "boolean"
    }
  },
  "required": [
    "fullPage"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json`.
