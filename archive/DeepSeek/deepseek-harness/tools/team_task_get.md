---
tool: team_task_get
harness: deepseek-harness
source_path: packages/team/tool-agent-team/src/index.ts
evidence_paths:
  - packages/team/tool-agent-team/src/index.ts
  - snapshots/session/team-targets/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `team_task_get`

## 1. Description（模型可见描述）

Read the complete latest value of one shared task before changing or executing it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | Shared task id. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      task_id: { type: 'string', required: true, description: 'Shared task id.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.
