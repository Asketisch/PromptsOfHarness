---
tool: muse_report_progress
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_report_progress`

## 1. Description（模型可见描述）

```text
Report active goal progress. percent_complete=100 is equivalent to muse.update_goal(status="complete").
```

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `current_work` | `string` | Yes | `-` | What you are doing now. |
| `next_work` | `string` | Yes | `-` | What you will do next. |
| `percent_complete` | `integer` | Yes | `-` | Approximate completion percentage from 0 to 100. |
| `snooze_minutes` | `integer` | No | `-` | Minutes to pause goal continuation turns while you have nothing useful to do but wait. Omit keeps any snooze; 0 clears it; clamped to 5-60. A completion notice or a user message ends the snooze early. snooze_reminder does not affect goal continuations. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.report_progress",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "current_work": {
        "description": "What you are doing now.",
        "type": "string"
      },
      "next_work": {
        "description": "What you will do next.",
        "type": "string"
      },
      "percent_complete": {
        "description": "Approximate completion percentage from 0 to 100.",
        "maximum": 100,
        "minimum": 0,
        "type": "integer"
      },
      "snooze_minutes": {
        "description": "Minutes to pause goal continuation turns while you have nothing useful to do but wait. Omit keeps any snooze; 0 clears it; clamped to 5-60. A completion notice or a user message ends the snooze early. snooze_reminder does not affect goal continuations.",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "current_work",
      "next_work",
      "percent_complete"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
