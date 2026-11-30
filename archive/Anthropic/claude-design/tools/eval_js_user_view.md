---
tool: eval_js_user_view
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `eval_js_user_view`

## 1. Description（模型可见描述）

Execute JavaScript in the USER's preview pane (not your own iframe) — only for state your iframe can't reproduce: live media streams, file-input previews, permission-gated APIs, or when the user explicitly asks you to look at what they see. Normal DOM/style queries use eval_js. Results reflect the user's current state, which may differ from yours.

Never clear or remove localStorage/sessionStorage/indexedDB entries — storage is shared with the user's live view and may hold their work.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `code` | `string` | Yes | `-` | JavaScript to execute in the user's preview. Last expression's value is returned. |
| `purpose` | `string` | No | `-` | Shown to the user as the status label while this check runs. A short present-progressive phrase in plain words — no jargon, under about 6 words: 'Checking your live preview'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "eval_js_user_view",
  "parameters": {
    "properties": {
      "code": {
        "description": "JavaScript to execute in the user's preview. Last expression's value is returned.",
        "type": "string"
      },
      "purpose": {
        "description": "Shown to the user as the status label while this check runs. A short present-progressive phrase in plain words — no jargon, under about 6 words: 'Checking your live preview'.",
        "type": "string"
      }
    },
    "required": [
      "code"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
