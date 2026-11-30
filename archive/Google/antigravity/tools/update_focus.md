---
tool: update_focus
harness: antigravity
source_path: Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-ide
---

# `update_focus`

## 1. Description（模型可见描述）

Updates the live status summary shown to the user while tool calls are collapsed.

Guidelines:
- Call this tool on multi-step tasks (3+ tool calls) to communicate your high-level goal instead of low-level per-tool activity. Skip it for simple replies or 1-2 tool lookups.
- Always call it in parallel alongside the first tool call of a new phase so it adds no extra turn latency.
- Call it again whenever you transition to a distinct new phase (e.g. from investigating code to editing files or running tests) so the displayed focus never goes stale.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `focus` | `string` | Yes | `-` | Concise present-participle phrase (3-8 words) describing the high-level task you are currently working on, e.g. 'Inspecting auth token refresh flow' or 'Running unit tests to verify fix'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "update_focus",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "focus": {
        "type": "string",
        "description": "Concise present-participle phrase (3-8 words) describing the high-level task you are currently working on, e.g. 'Inspecting auth token refresh flow' or 'Running unit tests to verify fix'."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "focus"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
