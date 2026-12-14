---
tool: ListSavedWorkflows
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `ListSavedWorkflows`

## 1. Description（模型可见描述）

Lists the dynamic workflows saved in this project (`.zcode/workflows/`, keyed on the session's working directory) and the global archive (`~/.zcode/workflows`, available from every project). These are workflow DEFINITIONS you can run, not past runs — for the run history use ListWorkflowRuns instead.

- Each row gives the name, what the workflow does, when to reach for it, and the arguments it takes.
- Run one by passing its name to CreateWorkflow as `saved: { name, args }`. The user still confirms the run.
- Check here before writing a workflow from scratch: if the project already saved one that fits, running it beats rebuilding it.
- `invalid` lists saved files that could not be read (usually a hand-edited metadata block). They are named so they can be fixed, not silently skipped.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {},
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
