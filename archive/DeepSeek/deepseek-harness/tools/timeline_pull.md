---
tool: timeline_pull
harness: deepseek-harness
source_path: snapshots/session/timeline-plan/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `timeline_pull`

## 1. Description（模型可见描述）

Check what remains before closing the current goal. Returns active or pending leaves in priority order, or blocked leaves if none are runnable. Paused leaves are counted but never suggested.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tree` | `string` | No | `-` | Existing tree for the current goal; defaults to the selected tree. Does not select it. |
| `limit` | `integer` | No | `-` | Maximum suggestions, 1–500. Default 12. hasMore indicates more candidates in the same category. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "tree": {
      "type": "string",
      "description": "Existing tree for the current goal; defaults to the selected tree. Does not select it."
    },
    "limit": {
      "type": "integer",
      "description": "Maximum suggestions, 1–500. Default 12. hasMore indicates more candidates in the same category."
    }
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.
