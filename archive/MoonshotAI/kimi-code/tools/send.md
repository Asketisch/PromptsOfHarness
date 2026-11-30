---
tool: send
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/send/send.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/send/send.md
  - packages/agent-core-v2/src/features/tower/tools/send/send.ts
  - packages/agent-core-v2/src/features/tower/tools/send/sendTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `send`

## 1. Description（模型可见描述）

Send an inbox message to a tower participant: a roster agent by name, "tower" (the control tower), or "all" (broadcast).

Recipients read it with TowerInbox. Sending to yourself or to an unknown name is rejected — the error lists the known names.

Delivery is push when the recipient is a roster agent mid-turn: the message is steered into its running turn as an injected directive at the next step boundary (the in-flight tool call finishes first). The tool result reports whether the message was steered, sits in an idle agent's inbox, or is undeliverable (no running task — resume the agent to deliver it). If a directive genuinely cannot wait, TaskStop the recipient's task and resume it with the message instead. TowerComplete and TowerReview store their standard notifications automatically; do not repeat those with a manual TowerSend.

If the tower state was lost (.tower/comms deleted while .tower/ survives), the send first recovers a minimal state stamped recoveredAt instead of failing, then delivers normally; a caller whose roster entry was lost is re-registered as a placeholder named after its agent id, and the result notes it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `to` | `string` | Yes | `-` | Recipient: a roster agent name, "tower", or "all" (broadcast) |
| `subject` | `string` | Yes | `-` | One-line subject; keep it greppable |
| `body` | `string` | Yes | `-` | Full message body (markdown) |
| `scope` | `string` | No | `-` | Optional scope tag (e.g. the mission id) |
| `action` | `string` | No | `-` | Optional action tag for machine routing |
| `consent_ref` | `string` | No | `-` | Optional reference to a consent/approval record this message relies on |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    to: z
      .string()
      .describe('Recipient: a roster agent name, "tower", or "all" (broadcast)'),
    subject: z.string().describe('One-line subject; keep it greppable'),
    body: z.string().describe('Full message body (markdown)'),
    scope: z.string().optional().describe('Optional scope tag (e.g. the mission id)'),
    action: z.string().optional().describe('Optional action tag for machine routing'),
    consent_ref: z
      .string()
      .optional()
      .describe('Optional reference to a consent/approval record this message relies on'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
