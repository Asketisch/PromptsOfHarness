---
tool: muse_subagent_wait
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_wait`

## 1. Description（模型可见描述）

Wait for a child result. timeout_ms defaults to 30000 ms and accepts 10000-300000. timeout or would_park leaves the child running. Finished results arrive automatically when your session is idle. Use muse.subagent_cancel to stop the child. Pass the spawn-returned subagent_id or exact agent_path.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_path` | `string` | No | `-` |  |
| `attempt_ref` | `string` | No | `-` |  |
| `cancellation_token_ref` | `string` | No | `-` |  |
| `command_id` | `string` | Yes | `-` | Idempotency key for this operation; does not select the child. |
| `subagent_id` | `string` | No | `-` |  |
| `timeout_ms` | `integer` | No | `30000` | Live-wait deadline in milliseconds. Defaults to 30000 when omitted; valid range is 10000 through 300000. Expiry returns timeout and leaves the child running. |
| `wait_for` | `string (`result_ready`, `task_terminal`)` | No | `-` | Use result_ready for the child result envelope. Use task_terminal only when a terminal task ref is enough. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_wait",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "agent_path": {
        "type": "string"
      },
      "attempt_ref": {
        "type": "string"
      },
      "cancellation_token_ref": {
        "type": "string"
      },
      "command_id": {
        "description": "Idempotency key for this operation; does not select the child.",
        "type": "string"
      },
      "subagent_id": {
        "type": "string"
      },
      "timeout_ms": {
        "default": 30000,
        "description": "Live-wait deadline in milliseconds. Defaults to 30000 when omitted; valid range is 10000 through 300000. Expiry returns timeout and leaves the child running.",
        "maximum": 300000,
        "minimum": 10000,
        "type": "integer"
      },
      "wait_for": {
        "description": "Use result_ready for the child result envelope. Use task_terminal only when a terminal task ref is enough.",
        "enum": [
          "result_ready",
          "task_terminal"
        ],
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
