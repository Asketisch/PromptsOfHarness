---
tool: muse_get_goal
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_get_goal`

## 1. Description（模型可见描述）

Read the active session goal and progress. Returns {"goal": null} when no goal is set. Do not call to orient yourself, to check whether a goal exists, or on a greeting — only call when you are already working on an explicit goal and need its current state.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.get_goal",
  "parameters": {
    "additionalProperties": false,
    "properties": {},
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
