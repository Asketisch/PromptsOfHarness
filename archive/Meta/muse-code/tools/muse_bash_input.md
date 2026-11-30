---
tool: muse_bash_input
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_bash_input`

## 1. Description（模型可见描述）

Send input to or terminate a running bash PTY session using the internal session_id handle returned by muse.bash — use it when a live interactive process needs input. Do not use it to poll a backgrounded command for completion: the final result is delivered automatically as runtime context, even after the turn ends. Each response returns only output not returned by an earlier response for that session; empty output with terminal status means all bytes were already delivered, while original_output_bytes remains cumulative. Exception: when a runtime overdue notice names a still-running session, you may inspect it or terminate it with muse.bash_input now. Do not narrate backgrounding, session ids, or delivery mechanics to the user unless asked.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `chars` | `string` | No | `-` | Characters to write. Empty or omitted means poll only; do not use empty polls to wait for a backgrounded command to finish. Exception: an empty poll of a session named by a runtime overdue notice is allowed. |
| `max_output_tokens` | `integer` | No | `-` | Maximum visible output budget. |
| `session_id` | `integer` | Yes | `-` | Internal bash session ID returned by muse.bash; use it for input or terminate calls, not as user-facing status. |
| `terminate` | `boolean` | No | `-` | Terminate the live session instead of writing input. |
| `yield_time_ms` | `integer` | No | `-` | Milliseconds to wait before returning output. Defaults to 250ms when chars are sent (capped at 30000ms) and 5000ms for an empty poll (capped at 300000ms); ignored when terminate is set — a terminate call waits until the session ends. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.bash_input",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "chars": {
        "description": "Characters to write. Empty or omitted means poll only; do not use empty polls to wait for a backgrounded command to finish. Exception: an empty poll of a session named by a runtime overdue notice is allowed.",
        "type": "string"
      },
      "max_output_tokens": {
        "description": "Maximum visible output budget.",
        "minimum": 1,
        "type": "integer"
      },
      "session_id": {
        "description": "Internal bash session ID returned by muse.bash; use it for input or terminate calls, not as user-facing status.",
        "type": "integer"
      },
      "terminate": {
        "description": "Terminate the live session instead of writing input.",
        "type": "boolean"
      },
      "yield_time_ms": {
        "description": "Milliseconds to wait before returning output. Defaults to 250ms when chars are sent (capped at 30000ms) and 5000ms for an empty poll (capped at 300000ms); ignored when terminate is set — a terminate call waits until the session ends.",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "session_id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
