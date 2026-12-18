---
tool: list_host
harness: deepseek-harness
source_path: snapshots/session/list-host/tool-schemas.expected.json
evidence_paths:
  - snapshots/session/list-host/tool-schemas.expected.json
  - snapshots/session/worktree-change-host/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `list_host`

## 1. Description（模型可见描述）

List the hosts your tool calls can run on and their display names.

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

- Included in initial session snapshot `snapshots/session/list-host/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/worktree-change-host/tool-schemas.expected.json`.
