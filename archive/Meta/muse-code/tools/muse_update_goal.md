---
tool: muse_update_goal
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_update_goal`

## 1. Description（模型可见描述）

Mark the active goal complete or blocked. Use complete only when no required work remains.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `status` | `string (`complete`, `blocked`)` | Yes | `-` | The terminal goal status to set. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.update_goal",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "status": {
        "description": "The terminal goal status to set.",
        "enum": [
          "complete",
          "blocked"
        ],
        "type": "string"
      }
    },
    "required": [
      "status"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
