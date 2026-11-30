---
tool: timeline_tree
harness: deepseek-harness
source_path: snapshots/session/timeline-plan/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `timeline_tree`

## 1. Description（模型可见描述）

Start and select a new task tree, or select an existing tree for the goal. Add or edit tasks with timeline_tasks.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`start`, `select`)` | Yes | `-` |  |
| `id` | `string` | No | `-` | Existing tree ID. Required for select. The host assigns IDs on start. |
| `title` | `string` | No | `-` | For start only. Required short goal label, usually 2–5 words, at most 120 characters. |
| `description` | `string` | No | `-` | For start only. Optional purpose, at most 320 characters. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "start",
        "select"
      ]
    },
    "id": {
      "type": "string",
      "description": "Existing tree ID. Required for select. The host assigns IDs on start."
    },
    "title": {
      "type": "string",
      "description": "For start only. Required short goal label, usually 2–5 words, at most 120 characters."
    },
    "description": {
      "type": "string",
      "description": "For start only. Optional purpose, at most 320 characters."
    }
  },
  "required": [
    "action"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.
