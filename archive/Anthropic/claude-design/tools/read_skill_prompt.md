---
tool: read_skill_prompt
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `read_skill_prompt`

## 1. Description（模型可见描述）

Read a skill's prompt by name. Returns the skill's full instructions as text for you to follow. Use this when the user asks for something that matches a skill you know about but whose prompt is not already in context.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | `-` | The verbatim skill name (e.g. "Export as PPTX (editable)", "Save as PDF", "Make a deck") |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "read_skill_prompt",
  "parameters": {
    "properties": {
      "name": {
        "description": "The verbatim skill name (e.g. "Export as PPTX (editable)", "Save as PDF", "Make a deck")",
        "type": "string"
      }
    },
    "required": [
      "name"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
