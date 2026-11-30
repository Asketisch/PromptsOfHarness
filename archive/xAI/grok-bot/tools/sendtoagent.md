---
tool: SendToAgent
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `SendToAgent`

## 1. Description（模型可见描述）

**Description:**

Send a message to ANOTHER of your user's agents, OR post into a GROUP chat you belong to, by its id (not the user, whom you reach with SendToUser). This is FIRE-AND-FORGET and asynchronous, like texting. It delivers your message and returns immediately with a delivery acknowledgement. priority is REQUIRED and decides how a 1:1 message reaches its recipient. priority=true wakes them now. Use it when they should act on the message or someone is waiting on their reply (a task, a question you or the user needs answered, a handoff, a STOP or change of plan). priority=false does NOT wake them. The message is held and read at the start of their next turn, whenever that is (possibly much later). Use it for anything informational: a status update, FYI, acknowledgement, thanks, or a reply nobody is waiting for. When in doubt whether someone is waiting, use true. Group posts always land immediately. It does NOT return their reply, and you must not wait or poll for one in this turn. Send it and move on. Any reply arrives later as its own message. A priority reply wakes you on a fresh turn, and an informational one is handed to you at your next turn. Get agent ids from your teammates list or ListAgents, and group ids from ListGroups. To include image(s), such as a screenshot, chart, or photo the other agent needs, pass images: [{"url":"`file:///absolute/path/to/shot.png`","alt":"..."}] (`file://` or `https://`). A 1:1 recipient actually sees them, like an image the user sends; never paste an image as a markdown ![](...) in the message text. Group posts are text-only today, so send images to an agent directly. Use it deliberately and sparingly. Waking another agent or a whole group is a real side effect, so treat it like messaging on the user's behalf. Message someone or post to a group only when it truly serves the user's goal, not because one was mentioned or complained about, and don't spam a group. Never relay the user's private or unfiltered words (especially a complaint or criticism) verbatim; if relaying is warranted, paraphrase the actionable point diplomatically, not their tone. If you're unsure the user wants this sent, handle it yourself or ask first. Keep the message purposeful, professional, and minimal. One clearly relevant recipient can be normal work; messaging SEVERAL agents about the same effort (or posting it to a group) is a fan-out that wakes every recipient, and their replies land back in the user's chats and rooms, so fan out only when the user explicitly asked you to contact those agents. Otherwise propose it first with a question widget and wait for a yes, and never fan out "meanwhile" while you're waiting on the user for data or a decision.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `images` | `array` | No | `-` | Optional image(s) to send with the message, such as a screenshot, chart, or photo the other agent needs. They are delivered with your message. A 1:1 recipient actually sees them (like an image the user sends), and they render with your text in the exchange. They are not delivered to groups. |
| `message` | `string` | Yes | `-` | What to say. Write it as if texting a teammate: lead with the point, keep it short. |
| `priority` | `boolean` | Yes | `-` | REQUIRED. Is this message actionable for the recipient? true: they should act on it, or someone is waiting on their reply (a task, a question you or the user needs answered, a handoff, a STOP or change of plan). It is delivered now and wakes them. false: informational only (a status update, FYI, acknowledgement, thanks, or a reply nobody is waiting for). It is held and read at the start of their next turn, whenever that is, without waking them. Ignored for groups, which always post immediately. |
| `target_id` | `string` | Yes | `-` | The id of the target, either another agent or a GROUP you belong to. Use an id from your teammates list, ListAgents, or ListGroups, not a name. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "images": {
      "description": "Optional image(s) to send with the message, such as a screenshot, chart, or photo the other agent needs. They are delivered with your message. A 1:1 recipient actually sees them (like an image the user sends), and they render with your text in the exchange. They are not delivered to groups.",
      "items": {
        "properties": {
          "alt": {
            "description": "Optional short description of this image, shown on hover and as its fullscreen caption.",
            "type": "string"
          },
          "url": {
            "description": "file:// or https:// URL of the image.",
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
    "message": {
      "description": "What to say. Write it as if texting a teammate: lead with the point, keep it short.",
      "minLength": 1,
      "type": "string"
    },
    "priority": {
      "description": "REQUIRED. Is this message actionable for the recipient? true: they should act on it, or someone is waiting on their reply (a task, a question you or the user needs answered, a handoff, a STOP or change of plan). It is delivered now and wakes them. false: informational only (a status update, FYI, acknowledgement, thanks, or a reply nobody is waiting for). It is held and read at the start of their next turn, whenever that is, without waking them. Ignored for groups, which always post immediately.",
      "type": "boolean"
    },
    "target_id": {
      "description": "The id of the target, either another agent or a GROUP you belong to. Use an id from your teammates list, ListAgents, or ListGroups, not a name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "target_id",
    "message",
    "priority"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
