---
tool: screenshot_user_view
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `screenshot_user_view`

## 1. Description（模型可见描述）

Screenshot the USER's preview pane (not your own iframe) — only for state your iframe can't reproduce: webcam/mic feeds, uploaded-file previews, live data, or when the user says "look at what I'm seeing". Normal verification uses screenshot. May fail if the user navigated away or is mid-interaction.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "screenshot_user_view",
  "parameters": {
    "properties": {},
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
