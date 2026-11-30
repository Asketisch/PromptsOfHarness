---
tool: monitor
harness: qwen-code
source_path: packages/core/src/tools/monitor.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `monitor`

## 1. Description（模型可见描述）

Runs a command and pushes each output line to you as an event (logs, watch builds, polling loops); is_background notifies you only once, when it exits.

' +
        'Use this tool for:
' +
        '- Watching log files: `tail -f /var/log/app.log`
' +
        '- Monitoring build output: `npm run build --watch`
' +
        '- Polling for state changes: `while true; do curl -s http://localhost:8080/health; sleep 1; done`
' +
        '- Watching file changes: `fswatch -r ./src`

' +
        'Each output line from the command becomes a notification event delivered to you. ' +
        'The monitor runs in the background — you can continue working while it streams events.

' +
        '**Auto-stop:** The monitor automatically stops after max_events (default 1000) events ' +
        'or after idle_timeout_ms (default 5 minutes) of silence. The process is killed when the monitor stops.

' +
        '**Do NOT use this tool for:**
' +
        '- One-shot commands (use run_shell_command instead)
' +
        '- Commands you need the full output from (use run_shell_command instead)
' +
        '- Commands with no output (use run_shell_command with is_background: true instead)

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | Shell command to run and monitor. Each output line (stdout and stderr) becomes an event notification. |
| `description` | `string` | No | `-` | Brief description of what this monitor watches (e.g., "webpack build output"). Truncated to 80 characters in display. |
| `max_events` | `integer` | No | `-` | Stop the monitor after this many events. Default 1000. Max 10000. |
| `idle_timeout_ms` | `integer` | No | `-` | Stop the monitor if no output for this many milliseconds. Default 300000 (5 min). Max 600000. |
| `directory` | `string` | No | `-` | (OPTIONAL) The absolute path of the directory to run the command in. If not provided, the project root directory is used. A directory outside the workspace requires approval. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          command: {
            type: 'string',
            description:
              'Shell command to run and monitor. Each output line (stdout and stderr) becomes an event notification.',
          },
          description: {
            type: 'string',
            description:
              'Brief description of what this monitor watches (e.g., "webpack build output"). Truncated to 80 characters in display.',
          },
          max_events: {
            type: 'integer',
            description:
              'Stop the monitor after this many events. Default 1000. Max 10000.',
          },
          idle_timeout_ms: {
            type: 'integer',
            description:
              'Stop the monitor if no output for this many milliseconds. Default 300000 (5 min). Max 600000.',
          },
          directory: {
            type: 'string',
            description:
              '(OPTIONAL) The absolute path of the directory to run the command in. If not provided, the project root directory is used. A directory outside the workspace requires approval.',
          },
        },
        required: ['command'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Execute`
