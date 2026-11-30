---
tool: github_prompt_install
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_prompt_install`

## 1. Description（模型可见描述）

Show an inline "Install GitHub App" banner. Call ONCE after a github_* tool 404s on a private repo the user expects to access, then end your turn.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_prompt_install",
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
