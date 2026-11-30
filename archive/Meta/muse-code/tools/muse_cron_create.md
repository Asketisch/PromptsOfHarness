---
tool: muse_cron_create
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_cron_create`

## 1. Description（模型可见描述）

Schedule a prompt to run later — once, or on a repeating 5-field local-time cron. Recurring jobs auto-expire after 7 days unless permanent is true. Returns a job id you can pass to muse.cron_delete.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cron` | `string` | Yes | `-` | 5-field cron in local time: "M H DoM Mon DoW". Avoid :00/:30 for approximate times. |
| `fire_immediately` | `boolean` | No | `-` | false (default) waits for the first cron slot; true requires recurring=true and returns an instruction to run the prompt now in this same turn while the stored job starts at the next cron slot. |
| `fire_when_active_run` | `boolean` | No | `-` | true (default) fires even while a run is active; false skips every scheduled fire that lands during an active run. |
| `permanent` | `boolean` | No | `-` | false (default) recurring jobs auto-expire after 7 days; true stores a permanent recurring job with no expiry, running until deleted. No effect on one-shot jobs. |
| `prompt` | `string` | Yes | `-` | The prompt to run at each fire. |
| `recurring` | `boolean` | No | `-` | true (default) repeats until deleted/expired; false fires once then deletes. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.cron_create",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "cron": {
        "description": "5-field cron in local time: "M H DoM Mon DoW". Avoid :00/:30 for approximate times.",
        "type": "string"
      },
      "fire_immediately": {
        "description": "false (default) waits for the first cron slot; true requires recurring=true and returns an instruction to run the prompt now in this same turn while the stored job starts at the next cron slot.",
        "type": "boolean"
      },
      "fire_when_active_run": {
        "description": "true (default) fires even while a run is active; false skips every scheduled fire that lands during an active run.",
        "type": "boolean"
      },
      "permanent": {
        "description": "false (default) recurring jobs auto-expire after 7 days; true stores a permanent recurring job with no expiry, running until deleted. No effect on one-shot jobs.",
        "type": "boolean"
      },
      "prompt": {
        "description": "The prompt to run at each fire.",
        "type": "string"
      },
      "recurring": {
        "description": "true (default) repeats until deleted/expired; false fires once then deletes.",
        "type": "boolean"
      }
    },
    "required": [
      "cron",
      "prompt"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
