---
tool: ready_for_verification
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `ready_for_verification`

## 1. Description（模型可见描述）

Call this at the end of each piece of work. It opens `path` in the user's tab bar, waits for it to load, then forks a background verifier subagent that reviews the output (console errors, screenshot, layout, JS probing, design-system adherence, recreation fidelity) in its own context so yours stays clean. The verifier is forked even when the load has console errors — it decides what is broken and calls you back via verification_feedback only if there is something to fix; no news is good news. Missing local file refs and a blank #root still return directly to you without forking (nothing to screenshot).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | HTML file to surface to the user |
| `skip_verifier_agent` | `boolean` | No | `-` | Default false. Set true to skip the background verifier for minor changes (trivial copy + color changes, repetitive changes, etc). The file is still opened for the user and the load is still checked. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "ready_for_verification",
  "parameters": {
    "properties": {
      "path": {
        "description": "HTML file to surface to the user",
        "type": "string"
      },
      "skip_verifier_agent": {
        "description": "Default false. Set true to skip the background verifier for minor changes (trivial copy + color changes, repetitive changes, etc). The file is still opened for the user and the load is still checked.",
        "type": "boolean"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
