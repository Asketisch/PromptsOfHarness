---
tool: schedule
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `schedule`

## 1. Description（模型可见描述）

Schedule a one-shot timer (DurationSeconds) or a recurring cron job (CronExpression) that notifies you via Prompt. This tool call runs as a background task and returns immediately; end your turn (call no more tools) to wait for notifications. A timer with a TimerCondition is cancelled early by a matching message, which is itself your wakeup. Set IsDaemon only for a cron that should keep firing after the current task is done. Set ExactTiming only when a cron must fire at the exact wall-clock time without jitter. Use the manage_task tool to cancel active schedules, and never use a shell sleep command as a timer.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `DurationSeconds` | `integer` | No | `-` | Seconds to wait for a one-shot timer. Mutually exclusive with CronExpression. |
| `CronExpression` | `string` | No | `-` | Standard 5-field cron expression for a recurring schedule (e.g. '*/5 * * * *' for every 5 minutes). Mutually exclusive with DurationSeconds. |
| `MaxIterations` | `integer` | No | `-` | Cron only. Maximum number of triggers before the schedule stops; defaults to unlimited. |
| `TimerCondition` | `string` | No | `-` | Timer only. Cancels the timer early when a matching message arrives: 'never' (default), 'any' (any message), or a sender ID (a message from that subagent or background task). |
| `Prompt` | `string` | Yes | `-` | Message sent to you as a high-priority notification when the timer fires or the cron triggers. |
| `IsDaemon` | `boolean` | No | `-` | Cron only. Set true only for an independent standing job that should keep firing after the current task is done. |
| `ExactTiming` | `boolean` | No | `-` | Cron only. Set true only when the user explicitly requires the schedule to fire at the exact wall-clock time without jitter. Leave false (the default) for polling, monitoring, or periodic tasks so triggers are jittered to avoid load spikes. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "schedule",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "DurationSeconds": {
        "type": "integer",
        "description": "Seconds to wait for a one-shot timer. Mutually exclusive with CronExpression."
      },
      "CronExpression": {
        "type": "string",
        "description": "Standard 5-field cron expression for a recurring schedule (e.g. '*/5 * * * *' for every 5 minutes). Mutually exclusive with DurationSeconds."
      },
      "MaxIterations": {
        "type": "integer",
        "description": "Cron only. Maximum number of triggers before the schedule stops; defaults to unlimited."
      },
      "TimerCondition": {
        "type": "string",
        "description": "Timer only. Cancels the timer early when a matching message arrives: 'never' (default), 'any' (any message), or a sender ID (a message from that subagent or background task)."
      },
      "Prompt": {
        "type": "string",
        "description": "Message sent to you as a high-priority notification when the timer fires or the cron triggers."
      },
      "IsDaemon": {
        "type": "boolean",
        "description": "Cron only. Set true only for an independent standing job that should keep firing after the current task is done."
      },
      "ExactTiming": {
        "type": "boolean",
        "description": "Cron only. Set true only when the user explicitly requires the schedule to fire at the exact wall-clock time without jitter. Leave false (the default) for polling, monitoring, or periodic tasks so triggers are jittered to avoid load spikes."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Prompt"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
