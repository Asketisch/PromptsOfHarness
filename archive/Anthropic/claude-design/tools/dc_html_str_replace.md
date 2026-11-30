---
tool: dc_html_str_replace
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `dc_html_str_replace`

## 1. Description（模型可见描述）

Edit a Design Component's template by exact string replacement. The replacement streams into the live preview as d_replace arrives. For the logic class use dc_js_str_replace.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `a_filename` | `string` | Yes | `-` | Path of the .dc.html to edit. |
| `b_multi` | `boolean` | No | `-` | Replace every occurrence of c_find (default false — c_find must be unique). |
| `c_find` | `string` | Yes | `-` | Exact current source text to replace. An empty string appends d_replace at the end. |
| `d_replace` | `string` | Yes | `-` | Replacement text. |
| `e_success_message` | `string` | No | `-` | Optional. A short user-facing confirmation shown if this edit succeeds (e.g. "Updated the price to $800."). Fill it ONLY when this single edit is your entire response to the user's request — never alongside other tool calls. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "dc_html_str_replace",
  "parameters": {
    "properties": {
      "a_filename": {
        "description": "Path of the .dc.html to edit.",
        "type": "string"
      },
      "b_multi": {
        "description": "Replace every occurrence of c_find (default false — c_find must be unique).",
        "type": "boolean"
      },
      "c_find": {
        "description": "Exact current source text to replace. An empty string appends d_replace at the end.",
        "type": "string"
      },
      "d_replace": {
        "description": "Replacement text.",
        "type": "string"
      },
      "e_success_message": {
        "description": "Optional. A short user-facing confirmation shown if this edit succeeds (e.g. "Updated the price to $800."). Fill it ONLY when this single edit is your entire response to the user's request — never alongside other tool calls.",
        "type": "string"
      }
    },
    "required": [
      "a_filename",
      "c_find",
      "d_replace"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
