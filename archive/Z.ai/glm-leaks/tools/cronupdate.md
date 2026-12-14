---
tool: CronUpdate
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `CronUpdate`

## 1. Description（模型可见描述）

Update selected definition fields of an existing scheduled automation in the current workspace while preserving its id and run history.

Usage:
- Use CronList first when the automation id is not already known. Never guess an automation id.
- Always pass title on every CronUpdate. Rewrite it so it describes the task after the update and keeps the user's natural-language schedule phrase consistent with cron; for example, changing every 5 minutes to every 6 minutes must also update the title.
- Apart from the required synchronized title, only pass fields the user asked to change. Omitted fields preserve their existing values.
- Interpret cron in the user's local timezone using five fields: minute hour day-of-month month day-of-week. Do not convert to UTC.
- To create or change every N minutes/hours/days/weeks/months/years, pass intervalUnit and interval together for every N-unit schedule. interval must be an integer from 1 to 200 even when cron could express N. Also pass a legal compatible cron with only the time/day/weekday/month slot; for example, every 40 days at 09:00 uses intervalUnit='daily', interval=40, cron='0 9 * * *'. Omit the pair only when preserving or using an ordinary calendar cron schedule.
- Use numeric maxRuns only with recurring=false. Setting recurring=true clears any old finite limit automatically; never combine recurring=true with a numeric maxRuns.
- CronUpdate cannot change workspace, session binding, model, provider, mode, thought level, run count, history, or enabled state.
- Do not simulate an update by deleting and recreating the automation.
- After a successful update, reply with only a brief confirmation. Do not restate the automation fields in a fenced code block or simulate a text file because the UI renders the updated automation card.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Automation id returned by CronCreate or CronList |
| `cron` | `string` | No | `-` | Replacement standard 5-field cron expression in the user's local timezone. Omit to preserve the existing schedule. Do not convert to UTC. |
| `prompt` | `string` | No | `-` | Replacement prompt for future scheduled fires. Omit to preserve the existing prompt. |
| `title` | `string` | Yes | `-` | Required synchronized automation title describing the task after this update. Keep the user's natural-language schedule phrase consistent with cron (for example, changing every 5 minutes to every 6 minutes must also change the title), and update the title when the prompt meaning changes. |
| `recurring` | `boolean` | No | `-` | Replacement recurrence mode. true repeats indefinitely and clears any old finite maxRuns limit; false is finite. Do not combine true with a numeric maxRuns. |
| `maxRuns` | `any` | No | `-` | Replacement maximum successful scheduled dispatch count for recurring=false. null clears the existing limit and is valid only when recurring=true is included in the same update; when recurring=true is supplied without maxRuns, the service clears the old limit automatically. |
| `intervalUnit` | `string (`minute`, `hourly`, `daily`, `weekly`, `monthly`, `yearly`)` | No | `-` | Switch this automation to a long recurring interval whose step exceeds a cron field ceiling (hourly N>24, daily N>31, etc.). Pair with interval and submit a legal compatible cron (omit cron to keep the existing schedule's minute). |
| `interval` | `integer` | No | `-` | Positive integer interval paired with intervalUnit. Must be set together with intervalUnit. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "minLength": 1,
      "description": "Automation id returned by CronCreate or CronList"
    },
    "cron": {
      "type": "string",
      "minLength": 1,
      "description": "Replacement standard 5-field cron expression in the user's local timezone. Omit to preserve the existing schedule. Do not convert to UTC."
    },
    "prompt": {
      "type": "string",
      "minLength": 1,
      "description": "Replacement prompt for future scheduled fires. Omit to preserve the existing prompt."
    },
    "title": {
      "type": "string",
      "minLength": 1,
      "description": "Required synchronized automation title describing the task after this update. Keep the user's natural-language schedule phrase consistent with cron (for example, changing every 5 minutes to every 6 minutes must also change the title), and update the title when the prompt meaning changes."
    },
    "recurring": {
      "type": "boolean",
      "description": "Replacement recurrence mode. true repeats indefinitely and clears any old finite maxRuns limit; false is finite. Do not combine true with a numeric maxRuns."
    },
    "maxRuns": {
      "description": "Replacement maximum successful scheduled dispatch count for recurring=false. null clears the existing limit and is valid only when recurring=true is included in the same update; when recurring=true is supplied without maxRuns, the service clears the old limit automatically.",
      "oneOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0
        },
        {
          "type": "null"
        }
      ]
    },
    "intervalUnit": {
      "type": "string",
      "enum": [
        "minute",
        "hourly",
        "daily",
        "weekly",
        "monthly",
        "yearly"
      ],
      "description": "Switch this automation to a long recurring interval whose step exceeds a cron field ceiling (hourly N>24, daily N>31, etc.). Pair with interval and submit a legal compatible cron (omit cron to keep the existing schedule's minute)."
    },
    "interval": {
      "type": "integer",
      "minimum": 1,
      "maximum": 200,
      "description": "Positive integer interval paired with intervalUnit. Must be set together with intervalUnit."
    }
  },
  "required": [
    "id",
    "title"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
