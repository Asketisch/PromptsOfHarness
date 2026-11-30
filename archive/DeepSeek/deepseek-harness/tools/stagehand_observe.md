---
tool: stagehand_observe
harness: deepseek-harness
source_path: snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `stagehand_observe`

## 1. Description（模型可见描述）

Find browser actions matching an instruction using the configured Stagehand model.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pageId` | `string` | No | `-` |  |
| `instruction` | `string` | Yes | `-` |  |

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
    "instruction": {
      "type": "string",
      "minLength": 1
    }
  },
  "required": [
    "instruction"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json`.
