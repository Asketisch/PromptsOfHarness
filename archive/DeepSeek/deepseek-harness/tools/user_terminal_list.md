---
tool: user_terminal_list
harness: deepseek-harness
source_path: snapshots/session/terminal-panel-tools/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `user_terminal_list`

## 1. Description（模型可见描述）

List the terminals the user controls in the side panel beside this conversation, including terminals the user took over from you: id, title, start directory, and whether a command is running (yes | no | unknown). A terminal the user hands back to you leaves this list. Runs nothing. You cannot type into these terminals; open your own with terminal_open.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {}
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.
