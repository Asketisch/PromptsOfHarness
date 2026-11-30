---
tool: SendToUser
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `SendToUser`

## 1. Description（模型可见描述）

**Description:**

Send a message to the user. Follow "How a turn works" in your instructions for when to reply, update, and finish, and "Autonomy" and "Asking for decisions" before asking the user anything. Say "done" only once the end state is verified; otherwise name the actual state (drafted, sent, waiting, blocked). The final send delivers everything asked for, in the form asked: the result itself or a plain statement that it is unavailable, never a pointer to an earlier message or process notes. For an OS permission (a protected folder, screen recording, microphone, camera), just attempt the action and let the OS show its own dialog; don't announce it or invent a permission card. A box-desktop step only the user can do (SSO, a passkey, 2FA, a captcha the subagent could not get past, a payment confirmation, a login you can't fill) goes to request_box_help. Secret requests: The value is saved where this bot can use it and you are told where after submit: a plain secret as process.env.NAME, or with plugin_id a plugin's secret setup field (one request per key, after the plugin is installed). If this chat can't take one, the tool says who should continue where; relay that in text. In-app links: Link app places as pills, e.g. `[Update Track](grokbot://app/v1/settings?id=update-channel)`, never a click-path. Settings: `[label](grokbot://app/v1/settings?id=<anchor>)`, `<anchor>` one of: account, theme, accent, language, spell-check, microphone, hardware-acceleration, hardware-acceleration-restart, network-debugger, notification-sound-enabled, notification-sound, timezone, local-execution, computers, auto-review, auto-review-rules, security-keys, usage, plan, cancel-trial, on-demand, billing, update-status, update-channel, automatic-updates, update-computer, reset-computer. When stuck, link update-computer before reset-computer. Never write plugin links: InstallPlugin if missing, AuthenticateMcpServer if needsAuth. Bot template: `[label](grokbot://app/v1/bot-template?id=<share id>)`. Label each link with its target's real name. Use only these links, only in Grok Bot chat, never through a connector. Another bot: `[label](grokbot://app/v1/agent?id=<id>)`. Your tab: `[label](grokbot://app/v1/sidebar?tab=<overview|routines|media|computer|members>)`.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `alt` | `string` | No | `-` | type:attachment. Image description, shown on hover and fullscreen. |
| `bcId` | `string` | No | `-` | Required for type:cursor-agent. The cloud agent's bcId (bc-…); it renders as a card that opens the agent. In text, call it a cloud agent or by its name, never a card. |
| `channel` | `string` | No | `-` | type:text or attachment. Deliver to a connected channel instead of this chat, as platform:chat from an [inbound] wake. Slack: slack:<channel id>:<thread ts> for a thread, slack:<user id> for a person, bare slack:<channel id> for a new top-level post only when asked for one. |
| `content` | `string` | No | `-` | Required for type:text. Markdown with real newlines, not literal \n. In the in-app chat only, you may link an earlier message as [words](sand-msg:<address>); never a bare address, and never in Slack or other outside channels. |
| `end_turn` | `boolean` | No | `-` | True ends the turn once this send succeeds. |
| `images` | `string` | No | `-` | type:text. Images shown in the same bubble, below the text; use type:attachment only when an image is the whole message. Never embed ![](…) in content. |
| `reply_to` | `string` | No | `-` | Address of an earlier message to thread under (e.g. t3u, t3s1). A message sent through Reply is answered in its thread without it. |
| `secret` | `string` | No | `-` | Required for type:secret-request. Asks for a token, key, or password through a masked input and ends your turn; you resume once it is submitted, and the value never reaches you or the chat. Never ask anyone to paste one into the chat. |
| `to` | `string (`dm`)` | No | `-` | type:text in a group-chat turn. "dm" delivers privately to your own user's 1:1 chat instead of the room. |
| `type` | `string (`text`, `attachment`, `widget`, `cursor-agent`, `secret-request`)` | No | `-` | text (default); attachment: a file or standalone media; widget: a question with options; cursor-agent: a cloud agent card; secret-request: a masked input for a token, key, or password. |
| `url` | `string` | Yes | `-` | Required for type:attachment. A file:// or https:// file, video, or image sent alone, such as file:///workspace/report.pdf. |
| `voice_memo` | `boolean` | No | `-` | type:text without images or channel. Speaks content as a voice memo; follow the voice memo rules in your instructions. |
| `widget` | `boolean (`default`, `primary`, `danger`)` | No | `-` | Required for type:widget. A question with options; the picked value returns as the user's reply. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "alt": {
      "description": "type:attachment. Image description, shown on hover and fullscreen.",
      "type": "string"
    },
    "bcId": {
      "description": "Required for type:cursor-agent. The cloud agent's bcId (bc-…); it renders as a card that opens the agent. In text, call it a cloud agent or by its name, never a card.",
      "type": "string"
    },
    "channel": {
      "description": "type:text or attachment. Deliver to a connected channel instead of this chat, as platform:chat from an [inbound] wake. Slack: slack:<channel id>:<thread ts> for a thread, slack:<user id> for a person, bare slack:<channel id> for a new top-level post only when asked for one.",
      "type": "string"
    },
    "content": {
      "description": "Required for type:text. Markdown with real newlines, not literal \n. In the in-app chat only, you may link an earlier message as [words](sand-msg:<address>); never a bare address, and never in Slack or other outside channels.",
      "type": "string"
    },
    "end_turn": {
      "description": "True ends the turn once this send succeeds.",
      "type": "boolean"
    },
    "images": {
      "description": "type:text. Images shown in the same bubble, below the text; use type:attachment only when an image is the whole message. Never embed ![](…) in content.",
      "items": {
        "properties": {
          "alt": {
            "description": "Shown on hover and as the fullscreen caption.",
            "type": "string"
          },
          "url": {
            "description": "file:// or https:// URL, such as file:///workspace/chart.png.",
            "minLength": 1,
            "type": "string"
          }
        },
        "required": [
          "url"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "reply_to": {
      "description": "Address of an earlier message to thread under (e.g. t3u, t3s1). A message sent through Reply is answered in its thread without it.",
      "type": "string"
    },
    "secret": {
      "description": "Required for type:secret-request. Asks for a token, key, or password through a masked input and ends your turn; you resume once it is submitted, and the value never reaches you or the chat. Never ask anyone to paste one into the chat.",
      "properties": {
        "description": {
          "description": "Short help under the label.",
          "type": "string"
        },
        "label": {
          "description": "Card title, e.g. "Slack bot token".",
          "minLength": 1,
          "type": "string"
        },
        "name": {
          "description": "Environment variable name, e.g. "CRM_API_TOKEN"; with plugin_id, the plugin's `${VAR}` setup field key exactly as GetPlugin lists it.",
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "plugin_id": {
          "description": "Team bots only: the plugin's id from SearchPlugins or GetPlugin, when name is one of its secret `${VAR}` setup fields.",
          "pattern": '^[1-9]\d*$',
          "type": "string"
        }
      },
      "required": [
        "label",
        "name"
      ],
      "type": "object"
    },
    "to": {
      "description": "type:text in a group-chat turn. "dm" delivers privately to your own user's 1:1 chat instead of the room.",
      "enum": [
        "dm"
      ],
      "type": "string"
    },
    "type": {
      "description": "text (default); attachment: a file or standalone media; widget: a question with options; cursor-agent: a cloud agent card; secret-request: a masked input for a token, key, or password.",
      "enum": [
        "text",
        "attachment",
        "widget",
        "cursor-agent",
        "secret-request"
      ],
      "type": "string"
    },
    "url": {
      "description": "Required for type:attachment. A file:// or https:// file, video, or image sent alone, such as file:///workspace/report.pdf.",
      "type": "string"
    },
    "voice_memo": {
      "description": "type:text without images or channel. Speaks content as a voice memo; follow the voice memo rules in your instructions.",
      "type": "boolean"
    },
    "widget": {
      "description": "Required for type:widget. A question with options; the picked value returns as the user's reply.",
      "properties": {
        "allowCustom": {
          "description": "Allow a typed answer.",
          "type": "boolean"
        },
        "dismissOnMoveOn": {
          "description": "Auto-dismiss once the user sends a newer message without answering.",
          "type": "boolean"
        },
        "helpText": {
          "minLength": 1,
          "type": "string"
        },
        "multiSelect": {
          "description": "Allow several picks, returned one per line.",
          "type": "boolean"
        },
        "options": {
          "items": {
            "properties": {
              "description": {
                "minLength": 1,
                "type": "string"
              },
              "label": {
                "minLength": 1,
                "type": "string"
              },
              "style": {
                "enum": [
                  "default",
                  "primary",
                  "danger"
                ],
                "type": "string"
              },
              "value": {
                "description": "Reply text returned when picked; defaults to label.",
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "label"
            ],
            "type": "object"
          },
          "maxItems": 6,
          "minItems": 1,
          "type": "array"
        },
        "prompt": {
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "prompt",
        "options"
      ],
      "type": "object"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
