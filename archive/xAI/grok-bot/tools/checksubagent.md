---
tool: CheckSubagent
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `CheckSubagent`

## 1. Description（模型可见描述）

**Description:**

Check how a background subagent you dispatched (via Task) is doing without waiting for it to finish. Returns its status, how long it has been running, the tool calls it has made recently, and where to read its full play-by-play. Pass its id as subagent_id (the "Agent ID:" line of the Task result), or omit it to list every running subagent. Use this when a subagent, especially a computerUse one driving the box desktop, is taking a long time or might be stuck or looping, so you can decide whether to MessageSubagent it or StopSubagent it. This is read-only; it's not polling for completion (you're revived automatically when a subagent finishes).

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `subagent_id` | `string` | No | `-` | The subagent's id, from the "Agent ID:" line of the Task result that dispatched it. Omit to list every subagent currently running. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "subagent_id": {
      "description": "The subagent's id, from the "Agent ID:" line of the Task result that dispatched it. Omit to list every subagent currently running.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
