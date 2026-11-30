---
tool: run_workflow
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

# `run_workflow`

## 1. Description（模型可见描述）

Run a Python workflow script that orchestrates many agents and tool calls. Use it when the orchestration itself is code: fanning out over many independent pieces of work (files, modules, bugs, review angles), staged pipelines where each stage feeds the next, or aggregating, filtering, or cross-checking the results of many agents. Don't use it for a single delegated task; use a subagent. Read the run-workflow skill before writing a script: it documents the primitives, their arguments, and how the script runs. Unless it finishes within WaitMsBeforeAsync, the workflow runs in the background; you are notified when it ends.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Script` | `string` | No | `-` | Python source of the workflow script. Set exactly one of Script and ScriptPath. |
| `ScriptPath` | `string` | No | `-` | Absolute path of a Python workflow script file. Set exactly one of Script and ScriptPath. |
| `Args` | `object` | No | `-` | Optional arguments for the script, which reads them from the args dict. A workflow's Args must match the schema in its workflow.json. |
| `Description` | `string` | No | `-` | Brief summary of the workflow goal. |
| `Cwd` | `string` | No | `-` | Optional working directory for the script, as an absolute path. Defaults to the first workspace. |
| `WaitMsBeforeAsync` | `integer` | No | `-` | Optional. Milliseconds (up to 10000) to wait for the workflow to finish before backgrounding it; a workflow that finishes in time returns its result in this turn. 0 (the default) backgrounds it at once. Set it for quick call_tool fan-outs, not for workflows that run agents. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "run_workflow",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Script": {
        "type": "string",
        "description": "Python source of the workflow script. Set exactly one of Script and ScriptPath."
      },
      "ScriptPath": {
        "type": "string",
        "description": "Absolute path of a Python workflow script file. Set exactly one of Script and ScriptPath."
      },
      "Args": {
        "type": "object",
        "description": "Optional arguments for the script, which reads them from the args dict. A workflow's Args must match the schema in its workflow.json."
      },
      "Description": {
        "type": "string",
        "description": "Brief summary of the workflow goal."
      },
      "Cwd": {
        "type": "string",
        "description": "Optional working directory for the script, as an absolute path. Defaults to the first workspace."
      },
      "WaitMsBeforeAsync": {
        "type": "integer",
        "description": "Optional. Milliseconds (up to 10000) to wait for the workflow to finish before backgrounding it; a workflow that finishes in time returns its result in this turn. 0 (the default) backgrounds it at once. Set it for quick call_tool fan-outs, not for workflows that run agents."
      }
    },
    "additionalProperties": false,
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
