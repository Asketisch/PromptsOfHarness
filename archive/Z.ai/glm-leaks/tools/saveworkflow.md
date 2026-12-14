---
tool: SaveWorkflow
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `SaveWorkflow`

## 1. Description（模型可见描述）

Save a dynamic-workflow script with its metadata so it can be run again later by name (CreateWorkflow's `saved` source; ListSavedWorkflows lists them). The required `scope` decides whether it lives in this project or globally.

NEVER call this tool unsolicited: saving writes a file into the user's repository, and that is their decision. When a workflow you just built looks reusable, suggest saving it in one sentence and wait; call SaveWorkflow only after the user agrees, or when the user asks directly.

Load the `dynamic-workflows` skill with the Skill tool first: it carries the file format, the argument declarations and the authoring rules. The call is refused until that skill has been loaded in this session. Pass `script` (the body only) or `script_path` (a draft file, saved without re-emitting it), never both.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | No | `-` | File-safe identifier: letters, digits, dot, dash and underscore. |
| `description` | `string` | No | `-` | One line saying what the workflow does. |
| `whenToUse` | `string` | No | `-` | When this workflow is the right answer. |
| `args` | `object (`string`, `number`, `boolean`, `json`)` | No | `-` | Value type. "json" accepts any JSON value without further checking. |
| `script` | `string` | No | `-` | The script body, inline, without a metadata block. This OR `script_path`, never both. |
| `script_path` | `string` | No | `-` | A file holding the script body, usually a draft a result named. This OR `script`, never both. |
| `scope` | `string (`project`, `global`)` | No | `-` | "project" when the script depends on this repository; "global" when it depends on nothing in it. Required, no default. |
| `run_id` | `string` | No | `-` | Provenance only: the id of the run this workflow was distilled from, when saving a workflow that just ran. Pass it whenever you know it; it does not change what is saved. |
| `path` | `string` | No | `-` |  |
| `overwrite` | `boolean` | No | `-` |  |
| `shadowing` | `string (`hides_global`, `hidden_by_project`)` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "minLength": 1,
      "maxLength": 64,
      "description": "File-safe identifier: letters, digits, dot, dash and underscore."
    },
    "description": {
      "type": "string",
      "minLength": 1,
      "description": "One line saying what the workflow does."
    },
    "whenToUse": {
      "type": "string",
      "minLength": 1,
      "description": "When this workflow is the right answer."
    },
    "args": {
      "type": "object",
      "additionalProperties": {
        "type": "object",
        "properties": {
          "type": {
            "type": "string",
            "enum": [
              "string",
              "number",
              "boolean",
              "json"
            ],
            "description": "Value type. "json" accepts any JSON value without further checking."
          },
          "description": {
            "type": "string",
            "description": "What this argument means, for whoever calls the workflow later."
          },
          "required": {
            "type": "boolean",
            "description": "When true the workflow cannot run without this argument."
          },
          "default": {
            "description": "Value used when the caller omits this argument."
          }
        },
        "required": [
          "type"
        ],
        "additionalProperties": false
      },
      "description": "Argument declarations the script reads off `args`.",
      "propertyNames": {
        "type": "string"
      }
    },
    "script": {
      "type": "string",
      "description": "The script body, inline, without a metadata block. This OR `script_path`, never both."
    },
    "script_path": {
      "type": "string",
      "minLength": 1,
      "description": "A file holding the script body, usually a draft a result named. This OR `script`, never both."
    },
    "scope": {
      "type": "string",
      "enum": [
        "project",
        "global"
      ],
      "description": ""project" when the script depends on this repository; "global" when it depends on nothing in it. Required, no default."
    },
    "run_id": {
      "type": "string",
      "minLength": 1,
      "description": "Provenance only: the id of the run this workflow was distilled from, when saving a workflow that just ran. Pass it whenever you know it; it does not change what is saved."
    },
    "path": {
      "type": "string",
      "minLength": 1
    },
    "overwrite": {
      "type": "boolean"
    },
    "shadowing": {
      "type": "string",
      "enum": [
        "hides_global",
        "hidden_by_project"
      ]
    }
  },
  "required": [
    "name",
    "description",
    "scope"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
