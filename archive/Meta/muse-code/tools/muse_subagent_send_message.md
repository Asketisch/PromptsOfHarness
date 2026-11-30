---
tool: muse_subagent_send_message
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_send_message`

## 1. Description（模型可见描述）

Queue a message for a running child. Pass the spawn-returned subagent_id or exact agent_path.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_path` | `string` | No | `-` |  |
| `artifact_ref` | `string` | No | `-` |  |
| `command_id` | `string` | Yes | `-` | Idempotency key for this operation; does not select the child. Use a fresh command_id for each new operation. A followup must not reuse its child's spawn command_id. Exact retries keep the original command_id and arguments. |
| `interrupt` | `boolean` | No | `-` |  |
| `message` | `string` | Yes | `-` |  |
| `mode` | `string (`queue`, `followup`)` | No | `-` |  |
| `subagent_id` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_send_message",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "agent_path": {
        "type": "string"
      },
      "artifact_ref": {
        "type": "string"
      },
      "command_id": {
        "description": "Idempotency key for this operation; does not select the child. Use a fresh command_id for each new operation. A followup must not reuse its child's spawn command_id. Exact retries keep the original command_id and arguments.",
        "type": "string"
      },
      "interrupt": {
        "type": "boolean"
      },
      "message": {
        "type": "string"
      },
      "mode": {
        "enum": [
          "queue",
          "followup"
        ],
        "type": "string"
      },
      "subagent_id": {
        "type": "string"
      }
    },
    "required": [
      "command_id",
      "message"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
