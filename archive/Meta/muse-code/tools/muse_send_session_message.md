---
tool: muse_send_session_message
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_send_session_message`

## 1. Description（模型可见描述）

Send a local message to another session through its supported runtime route. The receipt_support object on semantic peer rows describes route capabilities: supported means that route can provide the named evidence, unsupported means it cannot, and unknown means support is not established. An omitted support field is unknown. These labels are separate from semantic receipt.* capability tokens and never prove a particular message reached a milestone. Sent requires complete transport handoff; delivered requires durable receiver custody; read requires the complete message in a dispatched model request. Read does not prove provider success, understanding, a reply, or completion of the requested task. Results retain their operation/admission meanings, including held or blocked admission; those labels alone do not prove a receipt milestone, and a result may lack a per-message receipt snapshot. Returning or canceling the tool wait alone proves neither message cancellation nor delivery failure. Unsupported or unknown receipts do not mean unread or failed. When confirmation matters, use available tools to correlate receiver evidence with this message, such as Codex rollout JSONL or the relevant tmux/PTY output. receipt_delivery_policy and receipt_wake_policy independently request how receipts return to this sending session; they do not change delivery of the outgoing message. A notify_only receipt stays outside model input.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `body` | `string` | Yes | `-` | Plain-text message, at most 8 KiB. |
| `conversation_id` | `string` | No | `-` | Optional local conversation/thread id. Omit it unless the user explicitly supplied one; never invent a value. |
| `delivery_policy` | `string (`queue_next_turn`, `steer_active_turn`, `notify_only`)` | No | `-` | Requested delivery behavior. Defaults to steer_active_turn. |
| `message_intent` | `string` | No | `-` | Choose "solicitation" when asking the peer to act or reply, or "notification" for a status update that needs no peer action or reply. Omitted intent defaults to solicitation behavior. Solicitations and omitted intent stop after three unanswered attempts to the same peer; notifications do not consume that allowance. Intent does not change delivery or wake behavior. Both use delivery_policy and wake_policy, which default to "steer_active_turn" and "wake_when_idle". |
| `receipt_delivery_policy` | `string` | No | `-` | Delivery of receipts back to this sending session. Defaults to steer_active_turn; notify_only stays outside model input. |
| `receipt_wake_policy` | `string` | No | `-` | Wake behavior for receipts returning to this sending session. Defaults to wake_when_idle independently of the outgoing message. |
| `target` | `string` | Yes | `-` | Exact canonical Session Name, full session UUID, or target_handle returned by list_peer_sessions. |
| `wake_policy` | `string` | No | `-` | Requested wake behavior. Defaults to wake_when_idle. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.send_session_message",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "Plain-text message, at most 8 KiB.",
        "type": "string"
      },
      "conversation_id": {
        "description": "Optional local conversation/thread id. Omit it unless the user explicitly supplied one; never invent a value.",
        "type": "string"
      },
      "delivery_policy": {
        "description": "Requested delivery behavior. Defaults to steer_active_turn.",
        "enum": [
          "queue_next_turn",
          "steer_active_turn",
          "notify_only"
        ],
        "type": "string"
      },
      "message_intent": {
        "description": "Choose "solicitation" when asking the peer to act or reply, or "notification" for a status update that needs no peer action or reply. Omitted intent defaults to solicitation behavior. Solicitations and omitted intent stop after three unanswered attempts to the same peer; notifications do not consume that allowance. Intent does not change delivery or wake behavior. Both use delivery_policy and wake_policy, which default to "steer_active_turn" and "wake_when_idle".",
        "type": "string"
      },
      "receipt_delivery_policy": {
        "description": "Delivery of receipts back to this sending session. Defaults to steer_active_turn; notify_only stays outside model input.",
        "type": "string"
      },
      "receipt_wake_policy": {
        "description": "Wake behavior for receipts returning to this sending session. Defaults to wake_when_idle independently of the outgoing message.",
        "type": "string"
      },
      "target": {
        "description": "Exact canonical Session Name, full session UUID, or target_handle returned by list_peer_sessions.",
        "type": "string"
      },
      "wake_policy": {
        "description": "Requested wake behavior. Defaults to wake_when_idle.",
        "type": "string"
      }
    },
    "required": [
      "target",
      "body"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
