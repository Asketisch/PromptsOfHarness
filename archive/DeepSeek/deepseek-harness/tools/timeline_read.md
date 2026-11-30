---
tool: timeline_read
harness: deepseek-harness
source_path: snapshots/session/timeline-plan/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `timeline_read`

## 1. Description（模型可见描述）

Read the selected plan, its discussions, and up to three recent reports. Filter by task for details or status for a short leaf list. Read a report or discussion by ID with report or annotation alone.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tree` | `string` | No | `-` | Optional existing tree ID to inspect without selecting it. |
| `task` | `string` | No | `-` | Task ID in that tree. Returns its details, metrics, and discussions alongside the plan and report overview. |
| `report` | `string` | No | `-` | Inspect one saved report and its discussion. |
| `annotation` | `string` | No | `-` | Saved discussion or pause/continue request ID; use alone. |
| `status` | `string (`unfinished`, `pending`, `active`, `paused`, `blocked`, `done`, `retired`)` | No | `-` | Leaf filter; unfinished includes pending, active, paused and blocked. Cannot combine with task. |
| `limit` | `integer` | No | `-` | Maximum leaves in a status query, 1–50. Default 12. Used alone, filters to unfinished leaves. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "tree": {
      "type": "string",
      "description": "Optional existing tree ID to inspect without selecting it."
    },
    "task": {
      "type": "string",
      "description": "Task ID in that tree. Returns its details, metrics, and discussions alongside the plan and report overview."
    },
    "report": {
      "type": "string",
      "description": "Inspect one saved report and its discussion."
    },
    "annotation": {
      "type": "string",
      "description": "Saved discussion or pause/continue request ID; use alone."
    },
    "status": {
      "type": "string",
      "description": "Leaf filter; unfinished includes pending, active, paused and blocked. Cannot combine with task.",
      "enum": [
        "unfinished",
        "pending",
        "active",
        "paused",
        "blocked",
        "done",
        "retired"
      ]
    },
    "limit": {
      "type": "integer",
      "description": "Maximum leaves in a status query, 1–50. Default 12. Used alone, filters to unfinished leaves."
    }
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.
