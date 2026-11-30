---
tool: ListMachines
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `ListMachines`

## 1. Description（模型可见描述）

**Description:**

List the user's registered machines with their machineId, label, kind (desktop, ios, or android), and current local-exec connection status. Pass a desktop's machineId to Shell, Read, or AwaitShell to use that machine instead of the box, or to CopyToBox and CopyFromBox for file transfers; a phone never takes those tools. Only a connected phone lists mobileLocalTools, each on-device tool with its state: ready, needs_permission (the phone can still ask for the OS permission), denied (only the phone's Settings app can grant it), or unavailable. A call to a tool still missing its permission posts a permission card in the chat for the user to tap; a phone without mobileLocalTools offers none right now. Messages the user sends from their desktop app carry a "[Sent from machine `<machineId>`]" note naming the machine they are on; when they don't say which machine to use, default to the one their latest message was sent from.

**Parameters:**

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {},
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
