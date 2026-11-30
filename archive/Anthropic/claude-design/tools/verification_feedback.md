---
tool: verification_feedback
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `verification_feedback`

## 1. Description（模型可见描述）

[verifier-only] Report your verification verdict and terminate. Call this ONCE when you are done checking. verdict: "done" if the output looks correct (layout, no console errors, content renders as intended); "needs_work" ONLY if there are real, actionable problems — not nitpicks. needs_work wakes the main agent to fix the issues you describe.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `description` | `string` | No | `-` | Required when verdict is needs_work. Specific, actionable description of what is broken and how you know (console error, visual defect in screenshot, etc). Omit when verdict is done. |
| `verdict` | `string (`done`, `needs_work`)` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "verification_feedback",
  "parameters": {
    "properties": {
      "description": {
        "description": "Required when verdict is needs_work. Specific, actionable description of what is broken and how you know (console error, visual defect in screenshot, etc). Omit when verdict is done.",
        "type": "string"
      },
      "verdict": {
        "enum": [
          "done",
          "needs_work"
        ],
        "type": "string"
      }
    },
    "required": [
      "verdict"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
