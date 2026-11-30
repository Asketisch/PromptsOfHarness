---
tool: snip
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `snip`

## 1. Description（模型可见描述）

Mark a range of conversation history for deferred removal.

Each user message ends with an [id:mNNNN] tag. Copy the exact tag values as from_id and to_id — do not guess IDs, find the actual tags on the messages you want to remove. Both IDs are inclusive: snip({from_id: "m0003", to_id: "m0007"}) removes m0003 through m0007. To remove a single message, use the same ID for both.

Snips are a REGISTRATION system, not immediate deletion. Registering is cheap and non-destructive — messages stay visible until context pressure builds, then all registered snips execute together. Register aggressively and early.

Register MANY snips. After finishing any distinct chunk of work, immediately register a snip for it. Good candidates: resolved explorations, completed multi-step operations whose intermediate steps are no longer needed, long tool outputs that have been acted upon, earlier drafts superseded by later versions.

You can call this multiple times to mark different ranges. Snipped content is silently removed with no placeholder — capture anything you still need (in a summary, file, or your response) before snipping.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `from_id` | `string` | Yes | `-` | The [id:...] tag value from the first user message to snip, inclusive (copy exactly, e.g. "m0003") |
| `reason` | `string` | No | `-` | Brief note on why this range is no longer needed (optional, for telemetry) |
| `to_id` | `string` | Yes | `-` | The [id:...] tag value from the last user message to snip, inclusive (copy exactly, e.g. "m0007") |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "snip",
  "parameters": {
    "properties": {
      "from_id": {
        "description": "The [id:...] tag value from the first user message to snip, inclusive (copy exactly, e.g. "m0003")",
        "type": "string"
      },
      "reason": {
        "description": "Brief note on why this range is no longer needed (optional, for telemetry)",
        "type": "string"
      },
      "to_id": {
        "description": "The [id:...] tag value from the last user message to snip, inclusive (copy exactly, e.g. "m0007")",
        "type": "string"
      }
    },
    "required": [
      "from_id",
      "to_id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
