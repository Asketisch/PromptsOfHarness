---
tool: Shell
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `Shell`

## 1. Description（模型可见描述）

**Description:**

Executes a given command in a shell session with optional foreground timeout.

Use it for commands, scripts, installs, and creating or converting files. Read files with Read rather than `cat`, `head`, or `tail`, search file contents with `rg` rather than `grep` or `find`, and wait for a background command with AwaitShell rather than `sleep`. Before a destructive git step (force-pushing, skipping hooks with `--no-verify`, amending or rebasing commits that are already pushed, `reset --hard`), tell the user what it would overwrite and get their confirmation first, even when they asked for it.

- Do not truncate output with `head`, `tail`, or `sed -n` solely to limit its size; large output is saved to a terminal file.
- Run independent commands as parallel Shell calls. Chain dependent commands with `&&`.

Omit machineId to run on your box. To run on one of the user's computers instead, call ListMachines and pass its machineId. Machine-targeted commands use that computer's filesystem and require the user's local-tool approval.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `block_until_ms` | `number` | No | `-` | How long to block and wait for the command to complete before moving it to background (in milliseconds). Defaults to 30000ms (30 seconds). Set to 0 to immediately run the command in the background. The timer includes the shell startup time. |
| `command` | `string` | Yes | `-` | The command to execute |
| `description` | `string` | No | `-` | Very short phrase naming what this command does; shown to the user after the word "Ran". Avoid leading with verbs or using trailing periods |
| `machineId` | `string` | No | `-` | Registered machine identifier. |
| `working_directory` | `string` | No | `-` | The absolute path to the working directory to execute the command in (defaults to current directory) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "block_until_ms": {
      "description": "How long to block and wait for the command to complete before moving it to background (in milliseconds). Defaults to 30000ms (30 seconds). Set to 0 to immediately run the command in the background. The timer includes the shell startup time.",
      "type": "number"
    },
    "command": {
      "description": "The command to execute",
      "type": "string"
    },
    "description": {
      "description": "Very short phrase naming what this command does; shown to the user after the word "Ran". Avoid leading with verbs or using trailing periods",
      "type": "string"
    },
    "machineId": {
      "description": "Registered machine identifier.",
      "type": "string"
    },
    "working_directory": {
      "description": "The absolute path to the working directory to execute the command in (defaults to current directory)",
      "type": "string"
    }
  },
  "required": [
    "command"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
