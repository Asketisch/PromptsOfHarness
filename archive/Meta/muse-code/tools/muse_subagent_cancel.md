---
tool: muse_subagent_cancel
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_cancel`

## 1. Description（模型可见描述）

Request child cancellation. Pass the spawn-returned subagent_id or exact agent_path.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_path` | `string` | No | `-` |  |
| `command_id` | `string` | Yes | `-` | Idempotency key for this operation; does not select the child. |
| `reason` | `string` | No | `-` |  |
| `subagent_id` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_cancel",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "agent_path": {
        "type": "string"
      },
      "command_id": {
        "description": "Idempotency key for this operation; does not select the child.",
        "type": "string"
      },
      "reason": {
        "type": "string"
      },
      "subagent_id": {
        "type": "string"
      }
    },
    "required": [
      "command_id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
