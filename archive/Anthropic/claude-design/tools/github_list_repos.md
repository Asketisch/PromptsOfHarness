---
tool: github_list_repos
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_list_repos`

## 1. Description（模型可见描述）

List repositories the connected GitHub App can access (full_name, default_branch, private, description). Scoped to where the app is INSTALLED — not all repos the user can see.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_list_repos",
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
