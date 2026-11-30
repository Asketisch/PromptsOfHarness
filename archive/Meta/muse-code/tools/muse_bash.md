---
tool: muse_bash
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_bash`

## 1. Description（模型可见描述）

Run a bash-compatible shell command. By default the runtime waits at most 10 seconds in the foreground; for a slow build or test, pass a larger yield_time_ms (up to 300000) to wait for it to finish in this one call. Commands still running after the wait remain managed by the runtime and return an internal session_id handle for muse.bash_input; final output arrives later as runtime context. A trailing `&`, `nohup`, or `disown` is rejected as unmanaged shell backgrounding; let the runtime manage a long command through yield_time_ms instead. The UI already shows running background status. Do not narrate backgrounding, session ids, current output, or wake/delivery mechanics: do not tell the user a command moved to the background, do not quote session ids, and do not mention delivery mechanics unless they explicitly ask. If there is no substantive next work after a command backgrounds, end the turn without extra status text. Use muse.bash_input only to send input to or terminate that live session, not to poll a backgrounded command for completion — the final output is delivered automatically. Exception: when a runtime overdue notice names a still-running session, you may inspect it or terminate it with muse.bash_input now. Never point a recursive content scan (`rg`, `grep -r`, `find | xargs grep`) at the workspace root or an unverified-size tree — use muse.search (bounded) or scope the scan to the subtree the task names. A scan that backgrounds is yours: harvest its result or terminate it via muse.bash_input before ending the turn; never re-issue a broader variant while an earlier run is pending — a pending scan is not a negative result.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | Bash-compatible shell command to execute. |
| `description` | `string` | Yes | `-` | 3–8 words; one line; sentence case; begin with a base-form action verb; avoid lifecycle or outcome words; no final period; match the conversation language |
| `login` | `boolean` | No | `-` | Run the shell with login semantics. |
| `max_output_tokens` | `integer` | No | `-` | Maximum visible output budget. |
| `sandbox_permissions` | `string (`use_default`, `require_escalated`)` | No | `-` | Per-command sandbox override. Defaults to use_default. If a bash command is blocked by the managed sandbox, retry it with require_escalated to request one-time human approval to run that command unsandboxed. |
| `shell` | `string` | No | `-` | Shell executable to run. |
| `timeout_ms` | `integer` | No | `-` | Optional hard kill deadline in milliseconds: when it expires the process is killed and reported as timed_out. This is not how long to wait for output — use yield_time_ms for that; a command still running after the yield keeps running in the background. Usually omit it. |
| `tty` | `boolean` | No | `-` | Allocate a PTY for interactive commands. |
| `unix_socket_paths` | `array` | No | `-` | Optional absolute paths to existing Unix sockets on macOS with managed proxy-only networking. Each target requires human Allow once approval for this command. Do not combine with require_escalated. Omit when networking is enabled. |
| `workdir` | `string` | No | `-` | Optional working directory for the command; it must already exist when you call the tool (a command cannot create its own workdir — use `cd` inside the command instead). Omit it to run in the workspace root. Registered sandbox mode is Managed: use only existing paths inside the workspace; /workspace is accepted only as a compatibility alias for the workspace root. A live permission-profile change can alter the final effective sandbox mode for an invocation; that final mode is authoritative. |
| `yield_time_ms` | `integer` | No | `-` | Milliseconds to wait before returning output. Defaults to 10000ms, capped at 300000ms; set this high (e.g. 120000) to wait for a slow build/test in one call. Still-running commands return an internal session_id handle. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.bash",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "command": {
        "description": "Bash-compatible shell command to execute.",
        "type": "string"
      },
      "description": {
        "description": "3–8 words; one line; sentence case; begin with a base-form action verb; avoid lifecycle or outcome words; no final period; match the conversation language",
        "type": "string"
      },
      "login": {
        "description": "Run the shell with login semantics.",
        "type": "boolean"
      },
      "max_output_tokens": {
        "description": "Maximum visible output budget.",
        "minimum": 1,
        "type": "integer"
      },
      "sandbox_permissions": {
        "description": "Per-command sandbox override. Defaults to use_default. If a bash command is blocked by the managed sandbox, retry it with require_escalated to request one-time human approval to run that command unsandboxed.",
        "enum": [
          "use_default",
          "require_escalated"
        ],
        "type": "string"
      },
      "shell": {
        "description": "Shell executable to run.",
        "type": "string"
      },
      "timeout_ms": {
        "description": "Optional hard kill deadline in milliseconds: when it expires the process is killed and reported as timed_out. This is not how long to wait for output — use yield_time_ms for that; a command still running after the yield keeps running in the background. Usually omit it.",
        "minimum": 1,
        "type": "integer"
      },
      "tty": {
        "description": "Allocate a PTY for interactive commands.",
        "type": "boolean"
      },
      "unix_socket_paths": {
        "description": "Optional absolute paths to existing Unix sockets on macOS with managed proxy-only networking. Each target requires human Allow once approval for this command. Do not combine with require_escalated. Omit when networking is enabled.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "workdir": {
        "description": "Optional working directory for the command; it must already exist when you call the tool (a command cannot create its own workdir — use `cd` inside the command instead). Omit it to run in the workspace root. Registered sandbox mode is Managed: use only existing paths inside the workspace; /workspace is accepted only as a compatibility alias for the workspace root. A live permission-profile change can alter the final effective sandbox mode for an invocation; that final mode is authoritative.",
        "type": "string"
      },
      "yield_time_ms": {
        "description": "Milliseconds to wait before returning output. Defaults to 10000ms, capped at 300000ms; set this high (e.g. 120000) to wait for a slow build/test in one call. Still-running commands return an internal session_id handle.",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "command",
      "description"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
