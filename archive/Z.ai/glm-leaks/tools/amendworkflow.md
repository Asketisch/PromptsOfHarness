---
tool: AmendWorkflow
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `AmendWorkflow`

## 1. Description（模型可见描述）

Amend an existing dynamic-workflow run with a revised script or revised settings. Starts a NEW run that supersedes the old one and imports its finished work as a cache, so only what you changed is paid for again. Works on ANY run of this project: completed, errored, stopped — or still running.

When to use:
- The run errored, or completed but needs one more stage: fix or extend the script and amend. Never rewrite the workflow from scratch with CreateWorkflow.
- The run is STILL RUNNING and is visibly going wrong: amend it NOW, in one call. Do not TaskStop it first and do not wait for it to finish — this tool stops the running predecessor and starts the revision; the earlier you amend, the less is re-paid.
- The user wants the same workflow with fewer subagents at once, its subagents on another model, or another name: amend with only that field and neither `path` nor `script`.
- To continue a stopped run unchanged, use ResumeWorkflowRun instead.

Load the `dynamic-workflows` skill with the Skill tool before revising a script: it carries the cache rules, what each omitted field keeps, and the confirmation rule. A call that passes `path` or `script` is refused until that skill has been loaded in this session; a settings-only call is not. Pass `path` (the run's script file, edited in place — the usual form) or `script` (the whole revised script inline), never both.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `run_id` | `string` | Yes | `-` | ID of the run to amend (from a result, a notification, GetWorkflowRun or ListWorkflowRuns). |
| `script` | `string` | No | `-` | The whole revised script, inline. This OR `path`, never both; omit both to keep the predecessor's script. |
| `path` | `string` | No | `-` | The revised script's file, usually the predecessor's own script file edited in place. This OR `script`, never both. |
| `name` | `string` | No | `-` | Display label for the new run; defaults to the predecessor's. |
| `max_concurrency` | `any` | No | `-` | Omit to keep the predecessor's limit, null to return to the default, a number to set one above or below it (only when the user asks). |
| `subagent_model` | `any` | No | `-` | Omit to keep the predecessor's choice, null for the session model, a model id to set one (only when the user asks). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "run_id": {
      "type": "string",
      "minLength": 1,
      "description": "ID of the run to amend (from a result, a notification, GetWorkflowRun or ListWorkflowRuns)."
    },
    "script": {
      "type": "string",
      "minLength": 1,
      "description": "The whole revised script, inline. This OR `path`, never both; omit both to keep the predecessor's script."
    },
    "path": {
      "type": "string",
      "minLength": 1,
      "description": "The revised script's file, usually the predecessor's own script file edited in place. This OR `script`, never both."
    },
    "name": {
      "type": "string",
      "minLength": 1,
      "description": "Display label for the new run; defaults to the predecessor's."
    },
    "max_concurrency": {
      "description": "Omit to keep the predecessor's limit, null to return to the default, a number to set one above or below it (only when the user asks).",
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
    "subagent_model": {
      "description": "Omit to keep the predecessor's choice, null for the session model, a model id to set one (only when the user asks).",
      "oneOf": [
        {
          "type": "string",
          "minLength": 1
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "run_id"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
