---
tool: run_command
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

# `run_command`

## 1. Description（模型可见描述）

Execute a command in the workspace. Operating System: mac. Shell: zsh. Each command runs in a new session (working directory changes and environment variables do not persist across calls). Commands that do not finish within the specified wait time continue running in the background as tasks; the system will notify you when they finish, so do not poll their status or set timers to check on them. Instead, set NotificationTimeoutSeconds to be notified if a command is still running after that long.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `CommandLine` | `string` | Yes | `-` | The exact command line string to execute. |
| `toolSummary` | `string` | Yes | `-` | Brief 2-5 word noun phrase describing the command task. Capitalize like a sentence. Some examples: 'Git status check', 'Unit test execution', 'Package build', 'Dev server startup'. |
| `WaitMsBeforeAsync` | `integer` | Yes | `-` | Milliseconds to wait for the command to finish before backgrounding it (500 to 10000). Set to a larger value (e.g. 5000-10000) for commands expected to finish synchronously; set to 500 for commands intended to run in the background. |
| `IsDaemon` | `boolean` | No | `-` | Set to true for long-running support processes that are meant to keep running in the background indefinitely and are not expected to finish on their own (e.g., dev servers, file watchers, tunnels). Leave false (the default) for normal commands that are expected to terminate. |
| `NotificationTimeoutSeconds` | `integer` | No | `-` | Optional. If the command runs for longer than this duration (in seconds) after the wait time (WaitMsBeforeAsync), the system will notify you that it is still running. Use this instead of setting a manual timer for checking status of commands. Highly recommended if the command is expected to terminate at all. Do not set this for daemon commands, which are expected to run indefinitely. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "run_command",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "CommandLine": {
        "type": "string",
        "description": "The exact command line string to execute."
      },
      "toolSummary": {
        "type": "string",
        "description": "Brief 2-5 word noun phrase describing the command task. Capitalize like a sentence. Some examples: 'Git status check', 'Unit test execution', 'Package build', 'Dev server startup'."
      },
      "WaitMsBeforeAsync": {
        "type": "integer",
        "description": "Milliseconds to wait for the command to finish before backgrounding it (500 to 10000). Set to a larger value (e.g. 5000-10000) for commands expected to finish synchronously; set to 500 for commands intended to run in the background."
      },
      "IsDaemon": {
        "type": "boolean",
        "description": "Set to true for long-running support processes that are meant to keep running in the background indefinitely and are not expected to finish on their own (e.g., dev servers, file watchers, tunnels). Leave false (the default) for normal commands that are expected to terminate."
      },
      "NotificationTimeoutSeconds": {
        "type": "integer",
        "description": "Optional. If the command runs for longer than this duration (in seconds) after the wait time (WaitMsBeforeAsync), the system will notify you that it is still running. Use this instead of setting a manual timer for checking status of commands. Highly recommended if the command is expected to terminate at all. Do not set this for daemon commands, which are expected to run indefinitely."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "CommandLine",
      "toolSummary",
      "WaitMsBeforeAsync"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
