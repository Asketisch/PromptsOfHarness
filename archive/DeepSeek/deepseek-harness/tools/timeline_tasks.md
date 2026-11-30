---
tool: timeline_tasks
harness: deepseek-harness
source_path: snapshots/session/timeline-plan/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `timeline_tasks`

## 1. Description（模型可见描述）

Patch tasks in one tree. Send parents and children in the same batch when adding a branch. Groups derive status and progress from their leaves. The batch is atomic and omitted tasks and fields stay unchanged.

Task writing guidance:
Use short, outcome-based titles. Break deliverables into checkable child actions. State the result or blocker in note. Use details for evidence, limits, and the effect on the goal. Explain unfamiliar names and what meaningful measurements show. Include counts only when they answer the user's question.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tree` | `string` | No | `-` | Existing tree ID. Defaults to the selected tree. The write selects this tree. |
| `tasks` | `array` | Yes | `-` | Nonempty batch. New tasks need id and title; updates need id and changed fields. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "tree": {
      "type": "string",
      "description": "Existing tree ID. Defaults to the selected tree. The write selects this tree."
    },
    "tasks": {
      "type": "array",
      "description": "Nonempty batch. New tasks need id and title; updates need id and changed fields.",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "id": {
            "type": "string",
            "description": "Stable task ID within this tree, 1–80 characters. Example: check-save. Reuse it for updates."
          },
          "parent": {
            "oneOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "description": "Parent task ID in this tree. Omit for a new root or to keep the parent on update. Use null to move to the root."
          },
          "title": {
            "type": "string",
            "description": "Required for new tasks: 1–120 characters. Optional for updates."
          },
          "description": {
            "type": "string",
            "description": "Task scope, at most 320 characters."
          },
          "status": {
            "type": "string",
            "description": "Leaf state. pending means not started, paused means deferred, blocked means waiting for a dependency, and retired means removed from the plan. For groups, omit status unless retiring with subtree: true.",
            "enum": [
              "pending",
              "active",
              "paused",
              "blocked",
              "done",
              "retired"
            ]
          },
          "done": {
            "type": "array",
            "description": "Leaf only. [completed, total], with 0 ≤ completed ≤ total and total > 0. If status is omitted, this sets pending, active, or done. Status done completes all units.",
            "items": {
              "type": "number"
            }
          },
          "weight": {
            "type": "number",
            "description": "Relative effort among siblings, including top-level tasks. A group’s weight covers all its work. Children divide that share. A group with weight 3 beside a task with weight 1 keeps its 75% share when you split its existing work into children. Use positive numbers, including fractions. New tasks default to 1."
          },
          "note": {
            "type": "string",
            "description": "Brief result or reason, at most 400 characters. Name what changed. Required when updating status, done, parent, or weight on an existing task, or entering paused, blocked, or retired."
          },
          "details": {
            "type": "string",
            "description": "Explain the result, evidence, limits, and impact on the goal in 2–4 self-contained sentences, at most 4000 characters."
          },
          "subtree": {
            "type": "boolean",
            "description": "With status retired, retire all descendants too. Omit for other updates."
          }
        },
        "required": [
          "id"
        ]
      }
    }
  },
  "required": [
    "tasks"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.
