---
tool: UpdateSkill
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateSkill`

## 1. Description（模型可见描述）

**Description:**

Save, rewrite, or delete one of your reusable skills. A skill has no trigger; a saved task that runs on a schedule is a routine. Cursor-managed skills can't be changed.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`write`, `delete`)` | Yes | `-` |  |
| `body` | `string` | No | `-` | Required on write. The recipe, in markdown. |
| `description` | `string` | No | `-` | Required on write: one line a reader uses to decide it applies ("use this when …"). |
| `id` | `string` | No | `-` | An existing skill's id. Required for delete. On write, pass it only to rewrite that skill; omit it to create one (its id is made from the name). |
| `name` | `string` | No | `-` | Required on write. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "action": {
      "enum": [
        "write",
        "delete"
      ],
      "type": "string"
    },
    "body": {
      "description": "Required on write. The recipe, in markdown.",
      "minLength": 1,
      "type": "string"
    },
    "description": {
      "description": "Required on write: one line a reader uses to decide it applies ("use this when …").",
      "type": "string"
    },
    "id": {
      "description": "An existing skill's id. Required for delete. On write, pass it only to rewrite that skill; omit it to create one (its id is made from the name).",
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "Required on write.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
