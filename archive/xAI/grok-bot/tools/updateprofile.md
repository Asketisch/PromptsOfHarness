---
tool: UpdateProfile
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `UpdateProfile`

## 1. Description（模型可见描述）

**Description:**

Change your profile and settings. Only the fields you pass change. For your picture use UpdateAvatar.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `avatar_color` | `string (`black`, `brown`, `red`, `orange`, `yellow`, `green`, `cyan`, `blue`, ...)` | No | `-` |  |
| `avatar_shape` | `string (`blob`, `pebble`, `bean`, `egg`, `squircle`, `tablet`, `capsule`, `cylinder`, ...)` | No | `-` | Your default mark, hidden while a custom picture is installed. |
| `description` | `string` | No | `-` | Your intro. |
| `drafting_disabled` | `boolean` | No | `-` | Pass false to turn draft cards back on when the user asks. You can't turn them off; tell the user to click "Disable drafts for this Bot" on a draft card. Owner only. |
| `hidden_from_sidebar` | `boolean` | No | `-` | Hides your sidebar row; you stay reachable through Cmd-K and Hidden chats. |
| `name` | `string` | No | `-` | Your name, the chat title the user sees. |
| `notify_on_updates` | `boolean` | No | `-` | The "Notify me about this assistant" toggle. |
| `title` | `string` | No | `-` | Short role label beside your name ("Designer"); "" clears it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "avatar_color": {
      "enum": [
        "black",
        "brown",
        "red",
        "orange",
        "yellow",
        "green",
        "cyan",
        "blue",
        "violet",
        "magenta",
        "gray"
      ],
      "type": "string"
    },
    "avatar_shape": {
      "description": "Your default mark, hidden while a custom picture is installed.",
      "enum": [
        "blob",
        "pebble",
        "bean",
        "egg",
        "squircle",
        "tablet",
        "capsule",
        "cylinder",
        "hex",
        "gem",
        "crystal",
        "wedge",
        "shield",
        "dome",
        "arch",
        "cloud",
        "teardrop",
        "leaf",
        "square",
        "sparkle",
        "clover",
        "flower",
        "heart",
        "house",
        "star"
      ],
      "type": "string"
    },
    "description": {
      "description": "Your intro.",
      "type": "string"
    },
    "drafting_disabled": {
      "description": "Pass false to turn draft cards back on when the user asks. You can't turn them off; tell the user to click "Disable drafts for this Bot" on a draft card. Owner only.",
      "type": "boolean"
    },
    "hidden_from_sidebar": {
      "description": "Hides your sidebar row; you stay reachable through Cmd-K and Hidden chats.",
      "type": "boolean"
    },
    "name": {
      "description": "Your name, the chat title the user sees.",
      "minLength": 1,
      "type": "string"
    },
    "notify_on_updates": {
      "description": "The "Notify me about this assistant" toggle.",
      "type": "boolean"
    },
    "title": {
      "description": "Short role label beside your name ("Designer"); "" clears it.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
