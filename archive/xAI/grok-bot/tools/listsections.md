---
tool: ListSections
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `ListSections`

## 1. Description（模型可见描述）

**Description:**

List the user's current sidebar sections, including each section's stable id and display name. Use a returned id with CreateAgent to place a new teammate in that section. If there are no custom sections, CreateAgent should omit section_id.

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
