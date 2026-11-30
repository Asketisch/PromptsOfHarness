---
tool: connect_github
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `connect_github`

## 1. Description（模型可见描述）

This tool shows the user nothing. To connect a repository, include a code-source question (kind "code-source") in an ask_user form — the card connects GitHub and picks the repo; if GitHub is already connected, use the github_* tools directly. Prefer that question over this tool; the github_* tools appear once connected.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "connect_github",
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
