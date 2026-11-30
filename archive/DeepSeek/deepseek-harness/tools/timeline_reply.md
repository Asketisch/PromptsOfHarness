---
tool: timeline_reply
harness: deepseek-harness
source_path: snapshots/session/timeline-plan/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `timeline_reply`

## 1. Description（模型可见描述）

Save one reply after addressing a discussion. For pause or continue, record the requested state on affected leaves before confirming it, or reply with the blocker. A reply alone leaves task state unchanged.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Discussion ID from the reply reference or timeline_read. |
| `text` | `string` | Yes | `-` | Brief, self-contained result or blocker, usually 1–3 sentences, at most 4000 characters. Saved replies cannot be replaced. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "description": "Discussion ID from the reply reference or timeline_read."
    },
    "text": {
      "type": "string",
      "description": "Brief, self-contained result or blocker, usually 1–3 sentences, at most 4000 characters. Saved replies cannot be replaced."
    }
  },
  "required": [
    "id",
    "text"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.
