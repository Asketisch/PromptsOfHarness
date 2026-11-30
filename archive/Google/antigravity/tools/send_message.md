---
tool: send_message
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

# `send_message`

## 1. Description（模型可见描述）

Send a message to another agent, such as a subagent or a peer. Not a channel to the user.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Recipient` | `string` | Yes | `-` | Conversation ID of the agent to message. |
| `Message` | `string` | Yes | `-` | Content of the message. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "send_message",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Recipient": {
        "type": "string",
        "minLength": 1,
        "description": "Conversation ID of the agent to message."
      },
      "Message": {
        "type": "string",
        "minLength": 1,
        "description": "Content of the message."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Recipient",
      "Message"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
