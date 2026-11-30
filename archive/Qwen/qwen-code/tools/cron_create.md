---
tool: cron_create
harness: qwen-code
source_path: packages/core/src/tools/cron-create.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `cron_create`

## 1. Description（模型可见描述）

Schedule a prompt to be enqueued at a future time. Use for both recurring schedules and one-shot reminders.

' +
        'Uses standard 5-field cron in the user's local timezone: minute hour day-of-month month day-of-week. "0 9 * * *" means 9am local — no timezone conversion needed.

' +
        '## One-shot tasks (recurring: false)

' +
        'For "remind me at X" or "at <time>, do Y" requests — fire once then auto-delete.
' +
        'Pin minute/hour/day-of-month/month to specific values:
' +
        '  "remind me at 2:30pm today to check the deploy" → cron: "30 14 <today_dom> <today_month> *", recurring: false
' +
        '  "tomorrow morning, run the smoke test" → cron: "57 8 <tomorrow_dom> <tomorrow_month> *", recurring: false

' +
        '## Recurring jobs (recurring: true, the default)

' +
        'For "every N minutes" / "every hour" / "weekdays at 9am" requests:
' +
        '  "*/5 * * * *" (every 5 min), "0 * * * *" (hourly), "0 9 * * 1-5" (weekdays at 9am local)

' +
        '## Avoid the :00 and :30 minute marks when the task allows it

' +
        'Every user who asks for "9am" gets `0 9`, and every user who asks for "hourly" gets `0 *` — which means requests from across the planet land on the API at the same instant. When the user's request is approximate, pick a minute that is NOT 0 or 30:
' +
        '  "every morning around 9" → "57 8 * * *" or "3 9 * * *" (not "0 9 * * *")
' +
        '  "hourly" → "7 * * * *" (not "0 * * * *")
' +
        '  "in an hour or so, remind me to..." → pick whatever minute you land on, don't round

' +
        'Only use minute 0 or 30 when the user names that exact time and clearly means it ("at 9:00 sharp", "at half past", coordinating with a meeting). When in doubt, nudge a few minutes early or late — the user will not notice, and the fleet will.

' +
        '## Durability

' +
        'By default (durable: false) the job lives only in this Qwen Code session — nothing is written to disk, and the job is gone when Qwen Code exits. ' +
        `Pass durable: true to write to ${CRON_TASKS_DISPLAY_PATH} so the job survives restarts. ` +
        'Only use durable: true when the user explicitly asks for persistence ("keep doing this every day", "set this up permanently"). ' +
        'Most "remind me in 5 minutes" requests should stay session-only.

' +
        '## Session binding

' +
        'By default (sessionMode: "unbound") a durable task stays unbound and uses the existing per-project scheduler owner; it does not reuse this conversation. ' +
        'Use sessionMode: "current" only when the user explicitly wants future runs to continue in this conversation. ' +
        'Current-session mode requires durable: true and an active daemon-backed prompt.

' +
        '## Gate (optional)

' +
        'Pass gate: a shell command run at each fire, outside the model, from the project directory. It decides whether the fire reaches you: nothing on stdout and exit 0 = the fire is skipped (no turn, nothing recorded); output = the fire is delivered with the output appended after the prompt, marked as data; a non-zero exit or a timeout = reported once, then counted until the command succeeds again or is blocked. ' +
        'Use it for watches that are usually quiet ("every 2 minutes, check this PR"): the command keeps its own cursor and prints only what changed, and the prompt says what to do with the output. The command is confirmed like a Monitor command when the task is created and then runs unattended. Write the prompt as instructions, not as a slash command. A gate needs a recurring task (a one-shot whose gate is quiet would be consumed with nothing delivered).

' +
        '## Runtime behavior

' +
        'Jobs only fire while the REPL is idle (not mid-query). The scheduler adds a small deterministic jitter on top of whatever you pick: recurring tasks fire up to 10% of their period late (max 15 min); one-shot tasks landing on :00 or :30 fire up to 90 s early. Picking an off-minute is still the bigger lever.

' +
        `${recurringExpiryBlurb(maxAgeDays)}

` +
        'Returns a job ID you can pass to CronDelete.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cron` | `string` | Yes | `-` | Standard 5-field cron expression in local time: "M H DoM Mon DoW" (e.g. "*/5 * * * *" = every 5 minutes, "30 14 28 2 *" = Feb 28 at 2:30pm local once). |
| `prompt` | `string` | Yes | `-` | The prompt to enqueue at each fire time. |
| `recurring` | `boolean` | No | `-` | true (default) = fire on every cron match until deleted${ Number.isFinite(maxAgeDays) ? |
| `durable` | `boolean` | No | `-` | true = persist to ${CRON_TASKS_DISPLAY_PATH} and survive restarts. false (default) = in-memory only, dies when Qwen Code exits. Use true only when the user asks the task to survive across sessions. |
| `sessionMode` | `string` | No | `-` | unbound (default) = preserve the existing unbound durable scheduler behavior. current = bind a durable task to this daemon conversation; requires durable: true. |
| `gate` | `string` | No | `-` | Shell command run at each fire, outside the model. Prints nothing and exits 0 = the fire is skipped and no turn runs. Prints output = the fire is delivered with the output. Exits non-zero or runs longer than ${CRON_GATE_TIMEOUT_MS / 1000} s = reported once, not at every fire. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          cron: {
            type: 'string',
            description:
              'Standard 5-field cron expression in local time: "M H DoM Mon DoW" (e.g. "*/5 * * * *" = every 5 minutes, "30 14 28 2 *" = Feb 28 at 2:30pm local once).',
          },
          prompt: {
            type: 'string',
            description: 'The prompt to enqueue at each fire time.',
          },
          recurring: {
            type: 'boolean',
            description:
              `true (default) = fire on every cron match until deleted${
                Number.isFinite(maxAgeDays)
                  ? ` or auto-expired after ${formatDays(maxAgeDays)}`
                  : ''
              }. ` +
              'false = fire once at the next match, then auto-delete. Use false for "remind me at X" one-shot requests with pinned minute/hour/dom/month.',
          },
          durable: {
            type: 'boolean',
            description: `true = persist to ${CRON_TASKS_DISPLAY_PATH} and survive restarts. false (default) = in-memory only, dies when Qwen Code exits. Use true only when the user asks the task to survive across sessions.`,
          },
          sessionMode: {
            type: 'string',
            enum: ['unbound', 'current'],
            description:
              'unbound (default) = preserve the existing unbound durable scheduler behavior. current = bind a durable task to this daemon conversation; requires durable: true.',
          },
          gate: {
            type: 'string',
            description: `Shell command run at each fire, outside the model. Prints nothing and exits 0 = the fire is skipped and no turn runs. Prints output = the fire is delivered with the output. Exits non-zero or runs longer than ${CRON_GATE_TIMEOUT_MS / 1000} s = reported once, not at every fire.`,
          },
        },
        required: ['cron', 'prompt'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
