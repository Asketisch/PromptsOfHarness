---
tool: muse_monitor
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_monitor`

## 1. Description（模型可见描述）

Monitor is for repeated events from one long-running source, never for a single completion: for one-shot work such as "tell me when the build is done", run the command once with muse.bash and report. Sources: a shell command (each stdout line is an event; exit ends the watch) or a WebSocket. Compose the one command that emits every signal you care about, failure as well as success, and never watch raw output: filter it to sparse state lines (e.g. `./job.sh 2>&1 | grep -E --line-buffered 'DONE|FAIL'`). Run the job inside the Monitor command itself, or watch one that is already running; do not start it separately with bash. After start, keep working; events arrive automatically as machine notifications, not user replies. Stop with work_stop. Timed ceiling: 30 minutes; persistent runs until work_stop or session end.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | No | `-` | Shell source (exactly one of command or ws). Each stdout line is an event; exit ends the watch. |
| `description` | `string` | Yes | `-` | Required. Short label for what this monitor watches. |
| `persistent` | `boolean` | No | `false` | No Monitor deadline until the source ends, work_stop, or session end. |
| `show_lines` | `boolean` | No | `false` | FEED: each line gets its own transcript cell. Set for a chat/connector listener, not a build log. |
| `timeout_ms` | `integer` | No | `300000` | Timed watches only. Kill after this deadline. Rejected with persistent. |
| `wake_delay_ms` | `integer` | No | `120000` | How long ordinary output may batch before waking an idle run. 0 = immediate; otherwise at least 1000. |
| `ws` | `string` | No | `-` | WebSocket source (exactly one of command or ws). ws:// or wss:// only; each UTF-8 text frame is an event, close ends the watch. |
| `ws_subprotocols` | `array` | No | `-` | Optional, ws only. RFC 6455 subprotocol tokens: each valid, no duplicates. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.monitor",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "command": {
        "description": "Shell source (exactly one of command or ws). Each stdout line is an event; exit ends the watch.",
        "type": "string"
      },
      "description": {
        "description": "Required. Short label for what this monitor watches.",
        "type": "string"
      },
      "persistent": {
        "default": false,
        "description": "No Monitor deadline until the source ends, work_stop, or session end.",
        "type": "boolean"
      },
      "show_lines": {
        "default": false,
        "description": "FEED: each line gets its own transcript cell. Set for a chat/connector listener, not a build log.",
        "type": "boolean"
      },
      "timeout_ms": {
        "default": 300000,
        "description": "Timed watches only. Kill after this deadline. Rejected with persistent.",
        "maximum": 1800000,
        "minimum": 1000,
        "type": "integer"
      },
      "wake_delay_ms": {
        "default": 120000,
        "description": "How long ordinary output may batch before waking an idle run. 0 = immediate; otherwise at least 1000.",
        "maximum": 1800000,
        "minimum": 0,
        "type": "integer"
      },
      "ws": {
        "description": "WebSocket source (exactly one of command or ws). ws:// or wss:// only; each UTF-8 text frame is an event, close ends the watch.",
        "type": "string"
      },
      "ws_subprotocols": {
        "description": "Optional, ws only. RFC 6455 subprotocol tokens: each valid, no duplicates.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "description"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
