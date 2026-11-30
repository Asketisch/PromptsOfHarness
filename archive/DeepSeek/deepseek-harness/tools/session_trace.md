---
tool: session_trace
harness: deepseek-harness
source_path: packages/experimental/tool-session-query/src/index.ts
evidence_paths:
  - packages/experimental/tool-session-query/src/index.ts
  - snapshots/session/session-query-spill/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `session_trace`

## 1. Description（模型可见描述）

Read the authorized session lineage around one session, including complete visible ancestor and descendant relationships.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `string` | No | `-` | Target session id. Omit for the current session. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "session_id": {
      "type": "string",
      "description": "Target session id. Omit for the current session."
    }
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/session-query-spill/tool-schemas.expected.json`.
