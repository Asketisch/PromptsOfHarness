---
tool: eval_js
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `eval_js`

## 1. Description（模型可见描述）

[verifier-only — main agent: use ready_for_verification instead] Execute JavaScript in the preview webview and return the JSON-serialized result — query the DOM, computed styles, text/attributes, interactive state. Runs in the preview page's context; timeout 10 seconds; errors (syntax, runtime, timeout) return as messages.

IMPORTANT: batch your checks — write ONE snippet that answers all questions and returns an object, e.g. "({btnCount: document.querySelectorAll('button').length, hasNav: !!document.querySelector('nav'), bodyBg: getComputedStyle(document.body).background})" (parens make it an expression). N serial calls are N full round-trips.

Never clear or remove localStorage/sessionStorage/indexedDB entries — storage is shared with the user's live view and may hold their work.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `code` | `string` | Yes | `-` | JavaScript code to execute. The last expression's value is returned. |
| `purpose` | `string` | No | `-` | Shown to the user as the status label while this check runs. A short present-progressive phrase in plain words — no jargon, under about 6 words: 'Checking the layout', 'Verifying button contrast'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "eval_js",
  "parameters": {
    "properties": {
      "code": {
        "description": "JavaScript code to execute. The last expression's value is returned.",
        "type": "string"
      },
      "purpose": {
        "description": "Shown to the user as the status label while this check runs. A short present-progressive phrase in plain words — no jargon, under about 6 words: 'Checking the layout', 'Verifying button contrast'.",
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
