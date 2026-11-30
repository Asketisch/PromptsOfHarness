---
tool: session_event_trace
harness: deepseek-harness
source_path: packages/experimental/tool-session-query/src/index.ts
evidence_paths:
  - packages/experimental/tool-session-query/src/index.ts
  - snapshots/session/session-query-spill/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `session_event_trace`

## 1. Description（模型可见描述）

Read every direct replacement and relationship to a cited source event for one event in an authorized session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `seq` | `integer` | Yes | `-` | Target event sequence number. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      ...toolInput.targetSessionParameter,
      seq: { type: 'integer', required: true, description: 'Target event sequence number.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/session-query-spill/tool-schemas.expected.json`.
