---
tool: CreateWorkflow
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `CreateWorkflow`

## 1. Description（模型可见描述）

Create and run a dynamic workflow: a TypeScript script that orchestrates multiple model-driven subagents with plain control flow (loops, conditionals, fan-out) and typed intermediate results. The script is typechecked, the user is asked to confirm it, and the run starts in the background; you are notified with its final result when it settles. Compilation errors come back as diagnostics.

When to use:
- The user explicitly asks for a workflow — "use a workflow", "with a workflow", "使用 workflow", "用工作流", or any phrasing that names workflow/工作流 as the means: this tool is mandatory. Do not substitute the Agent/Task subagent tools, do not do the work inline yourself, and do not judge the task too small for a workflow — the user chose the tool, and that choice is theirs. Size only decides how many subagents the script gets, never whether it is written.
- Without such an explicit request, do not start a workflow: delegate with the Agent tool or do the work yourself, even for multi-step or multi-subagent tasks.

Before writing or revising a script, load the `dynamic-workflows` skill with the Skill tool: it carries the facade declarations the script is checked against, the authoring rules, and this tool's full contract. A call that submits a script is refused until that skill has been loaded in this session; running a saved workflow by name is exempt.

Pass exactly one source: `script` (a one-off script written inline; it is saved to a draft file the result names — revise that file and resubmit with `path`, never paste the script again), `saved` (a workflow saved in this project or globally, by name; check ListSavedWorkflows before writing one from scratch), or `path` (a script file on disk, normally the file a previous result named). To change a run that already exists — errored, completed, stopped or still running — call AmendWorkflow instead of starting over.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | No | `-` | Short run label in the user's language. Always pass it for an inline script; defaults to the saved workflow's name. |
| `script` | `string` | No | `-` | The whole workflow script, inline. Exactly one of `script`, `saved` and `path`. |
| `saved` | `object` | No | `-` | A saved workflow to run, by name. Exactly one of `script`, `saved` and `path`. |
| `path` | `string` | No | `-` | A script file on disk (relative or absolute), usually the file a previous result named. Exactly one of `script`, `saved` and `path`. |
| `args` | `object` | No | `-` | Values for the arguments a `path` file declares. Only with `path`. |
| `max_concurrency` | `integer` | No | `-` | Subagents working at once, above or below the default. Only when the user asks for more or less parallelism; never as a reaction to provider errors. |
| `subagent_model` | `string` | No | `-` | Model for the subagents (`providerId/modelId` or a model id). Only when the user asks; you stay on the session model. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "minLength": 1,
      "description": "Short run label in the user's language. Always pass it for an inline script; defaults to the saved workflow's name."
    },
    "script": {
      "type": "string",
      "description": "The whole workflow script, inline. Exactly one of `script`, `saved` and `path`."
    },
    "saved": {
      "type": "object",
      "properties": {
        "name": {
          "type": "string",
          "minLength": 1,
          "maxLength": 64,
          "description": "Name of a saved workflow (see ListSavedWorkflows)."
        },
        "args": {
          "type": "object",
          "additionalProperties": {},
          "description": "Values for the arguments the saved workflow declares.",
          "propertyNames": {
            "type": "string"
          }
        },
        "path": {
          "type": "string",
          "minLength": 1
        },
        "scope": {
          "type": "string",
          "enum": [
            "project",
            "global"
          ],
          "description": "Which archive to take it from; omit for the normal lookup order."
        }
      },
      "required": [
        "name"
      ],
      "additionalProperties": false,
      "description": "A saved workflow to run, by name. Exactly one of `script`, `saved` and `path`."
    },
    "path": {
      "type": "string",
      "minLength": 1,
      "description": "A script file on disk (relative or absolute), usually the file a previous result named. Exactly one of `script`, `saved` and `path`."
    },
    "args": {
      "type": "object",
      "additionalProperties": {},
      "description": "Values for the arguments a `path` file declares. Only with `path`.",
      "propertyNames": {
        "type": "string"
      }
    },
    "max_concurrency": {
      "type": "integer",
      "exclusiveMinimum": 0,
      "description": "Subagents working at once, above or below the default. Only when the user asks for more or less parallelism; never as a reaction to provider errors."
    },
    "subagent_model": {
      "type": "string",
      "minLength": 1,
      "description": "Model for the subagents (`providerId/modelId` or a model id). Only when the user asks; you stay on the session model."
    }
  },
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
