---
tool: manage_subagents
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

# `manage_subagents`

## 1. Description（模型可见描述）

Manage the direct subagents of this conversation. 'list' reports each one's conversationId (the id used to kill or message it) and live state. Killing a subagent also kills its descendants and deletes their branched workspaces; logs and artifacts are preserved.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Action` | `string (`list`, `kill`, `kill_all`)` | Yes | `-` | 'list' lists active direct subagents; 'kill' terminates the subagents named in ConversationIds; 'kill_all' terminates all. |
| `ConversationIds` | `array` | No | `-` | Subagents to kill. Required for 'kill'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "manage_subagents",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Action": {
        "type": "string",
        "enum": [
          "list",
          "kill",
          "kill_all"
        ],
        "description": "'list' lists active direct subagents; 'kill' terminates the subagents named in ConversationIds; 'kill_all' terminates all."
      },
      "ConversationIds": {
        "items": {
          "type": "string"
        },
        "type": "array",
        "description": "Subagents to kill. Required for 'kill'."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Action"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
