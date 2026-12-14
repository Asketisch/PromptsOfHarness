---
tool: FillWorkflowHole
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `FillWorkflowHole`

## 1. Description（模型可见描述）

Supplies the body of a hole that a RUNNING dynamic-workflow run has reached and is waiting at. Starts nothing: the run keeps its id, journal and subagents, and grows by the statements you write.

- Takes run_id and hole_id — both from the hole notification (or from GetWorkflowRun's holes if that notification was lost). Only the branch parked at the hole waits; the rest of the run keeps going, and nothing times out.
- Read the run's draft at the path the notification names for context: the body is compiled WHERE THE HOLE STANDS and sees every binding declared before it. Write only the statements of the hole's function — not the `hole(...)` call, not an arrow, not the script around it — and return a value of the hole's type, or end with a new tail hole named for the next step when the workflow's shape is not known yet (the skill's §15).
- Rehearse fixed logic in EvalWorkflowSnippet first. A hole is filled once: a body under a loop runs on every iteration with that iteration's bindings.
- On diagnostics the fill is saved to a fill file; edit that file in place and resubmit with `path` instead of pasting the body again. To change anything OUTSIDE the hole, use AmendWorkflow.

Load the `dynamic-workflows` skill with the Skill tool before writing a body: it carries the facade the body is checked against and the hole rules. A call is refused until that skill has been loaded in this session. Pass `script` (the statements inline) or `path` (a file holding them), never both.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `run_id` | `string` | Yes | `-` | ID of the run that is waiting at the hole (from the hole notification). |
| `hole_id` | `string` | Yes | `-` | The hole's site id from the notification or from GetWorkflowRun's holes, e.g. `hole#21b40fca`. |
| `script` | `string` | No | `-` | The body: only the statements of the hole's function, inline. This OR `path`, never both. It is compiled where the hole stands and sees every binding declared before it; it must return the hole's type. |
| `path` | `string` | No | `-` | A file holding those statements — usually the fill file named by a rejected attempt, edited in place. This OR `script`, never both. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "run_id": {
      "type": "string",
      "minLength": 1,
      "description": "ID of the run that is waiting at the hole (from the hole notification)."
    },
    "hole_id": {
      "type": "string",
      "minLength": 1,
      "description": "The hole's site id from the notification or from GetWorkflowRun's holes, e.g. `hole#21b40fca`."
    },
    "script": {
      "type": "string",
      "minLength": 1,
      "description": "The body: only the statements of the hole's function, inline. This OR `path`, never both. It is compiled where the hole stands and sees every binding declared before it; it must return the hole's type."
    },
    "path": {
      "type": "string",
      "minLength": 1,
      "description": "A file holding those statements — usually the fill file named by a rejected attempt, edited in place. This OR `script`, never both."
    }
  },
  "required": [
    "run_id",
    "hole_id"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
