---
tool: muse_snooze_reminder
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_snooze_reminder`

## 1. Description（模型可见描述）

Temporarily suppress matching async reminder notifications.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `duration_steps` | `integer` | Yes | `-` | Number of model request steps to suppress matching reminders. |
| `reminder_kind` | `string` | Yes | `-` | The kind attribute from the <system-reminder> notification to suppress (e.g. 'skill', 'memory'). This is NOT the agent id. |
| `subject_key` | `string` | No | `-` | Optional narrower subject key to suppress. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.snooze_reminder",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "duration_steps": {
        "description": "Number of model request steps to suppress matching reminders.",
        "maximum": 32,
        "minimum": 1,
        "type": "integer"
      },
      "reminder_kind": {
        "description": "The kind attribute from the <system-reminder> notification to suppress (e.g. 'skill', 'memory'). This is NOT the agent id.",
        "type": "string"
      },
      "subject_key": {
        "description": "Optional narrower subject key to suppress.",
        "type": "string"
      }
    },
    "required": [
      "reminder_kind",
      "duration_steps"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
