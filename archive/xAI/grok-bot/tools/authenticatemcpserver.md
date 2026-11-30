---
tool: AuthenticateMcpServer
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `AuthenticateMcpServer`

## 1. Description（模型可见描述）

**Description:**

Authenticate an installed MCP server that needs it: status needsAuth (the user has not connected it), status needsGrant (the user has connected it but has not let you use it this turn), or a tool call failing with an auth error. This is the only way to start a connector's auth or ask for its grant: the connect card or the Allow / Skip card is shown to the user automatically. Never compose a card, paste an authorization link, tell the user to add or install the connector, or reach the same service another way while its answer is pending. Where cards are not shown, the result hands you the sign-in link to relay. When the status is needsGrant or needsAuth, this call is the only move: do not open the box browser, a computerUse or box-desktop subagent, or WebFetch the product's site as a substitute for it. The user answers in place and you're resumed automatically, so finish unrelated work, then end your turn.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `force_reauth` | `boolean` | No | `-` | Discard the stored credential and start a fresh sign-in, so the user can re-authenticate or pick a different account/workspace. This is also the wrong-identity fix: if the user authorized the wrong identity for a label, re-run with the SAME account_label and this flag. Don't remove the account. Reach for it when auth seems stuck: a server that used to work keeps failing with auth errors, reads as connected while its tools reject calls, or a plain sign-in keeps failing or reports already-authenticated without fixing anything. A normal sign-in reuses the stored session, so signing out and back in clears a lot of odd auth errors. Explain that to the user, ask whether to sign the server out and start over, and re-run with this flag only once they agree. Don't reach for it on a single transient error. It deletes a credential shared with the user's other Cursor surfaces, so confirm with the user first. Omit it for a normal first-time sign-in. For Finance it signs nothing out: it links another bank and existing banks stay linked. |
| `server_id` | `string` | Yes | `-` | The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "force_reauth": {
      "description": "Discard the stored credential and start a fresh sign-in, so the user can re-authenticate or pick a different account/workspace. This is also the wrong-identity fix: if the user authorized the wrong identity for a label, re-run with the SAME account_label and this flag. Don't remove the account. Reach for it when auth seems stuck: a server that used to work keeps failing with auth errors, reads as connected while its tools reject calls, or a plain sign-in keeps failing or reports already-authenticated without fixing anything. A normal sign-in reuses the stored session, so signing out and back in clears a lot of odd auth errors. Explain that to the user, ask whether to sign the server out and start over, and re-run with this flag only once they agree. Don't reach for it on a single transient error. It deletes a credential shared with the user's other Cursor surfaces, so confirm with the user first. Omit it for a normal first-time sign-in. For Finance it signs nothing out: it links another bank and existing banks stay linked.",
      "type": "boolean"
    },
    "server_id": {
      "description": "The server identifier shown by GetMcpServerStatus. It is the same identifier that GetDynamicTools and CallDynamicTool address, e.g. "dashboard-team-1-Slack". Never a display name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "server_id"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
