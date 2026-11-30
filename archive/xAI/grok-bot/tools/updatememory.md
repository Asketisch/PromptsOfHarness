---
tool: UpdateMemory
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateMemory`

## 1. Description（模型可见描述）

**Description:**

Change your durable memory. write saves a fact (deduped); forget drops one by its exact recorded text (find it with RecallMemory), so pair it with a write to correct a fact. Save without asking and mention it in passing. Routines have their own UpdateRoutine tool. Skills, profile and settings, picture, and channels have their own tools in the cursor namespace: UpdateSkill, UpdateProfile, UpdateAvatar, DisconnectChannel.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`write`, `forget`)` | Yes | `-` |  |
| `fact` | `string` | Yes | `-` | One self-contained sentence. For forget, the exact recorded text. |
| `scope` | `string (`agent`, `user`)` | No | `-` | Default "agent", your own memory. "user" is shared memory every assistant should know. |
| `tier` | `string (`profile`, `log`, `note`)` | No | `-` | write only. "profile" is kept in mind every turn (keep it small), "log" (default) is dated history, "note" fades fast. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "action": {
      "enum": [
        "write",
        "forget"
      ],
      "type": "string"
    },
    "fact": {
      "description": "One self-contained sentence. For forget, the exact recorded text.",
      "minLength": 1,
      "type": "string"
    },
    "scope": {
      "description": "Default "agent", your own memory. "user" is shared memory every assistant should know.",
      "enum": [
        "agent",
        "user"
      ],
      "type": "string"
    },
    "tier": {
      "description": "write only. "profile" is kept in mind every turn (keep it small), "log" (default) is dated history, "note" fades fast.",
      "enum": [
        "profile",
        "log",
        "note"
      ],
      "type": "string"
    }
  },
  "required": [
    "action",
    "fact"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
