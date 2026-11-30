---
tool: team_task_create
harness: deepseek-harness
source_path: packages/team/tool-agent-team/src/index.ts
evidence_paths:
  - packages/team/tool-agent-team/src/index.ts
  - snapshots/session/team-targets/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `team_task_create`

## 1. Description（模型可见描述）

Create one unowned pending task on the shared Team task board.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `subject` | `string` | Yes | `-` | Concise task title. |
| `description` | `string` | Yes | `-` | Complete task details and acceptance criteria. |
| `blocked_by` | `array` | No | `-` | Task ids that must complete first. |
| `write_scopes` | `array` | No | `-` | Advisory file or directory prefixes relative to the workspace root; no absolute paths or ".." segments. Omit or pass [] if no workspace files will be modified. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      subject: { type: 'string', required: true, description: 'Concise task title.' },
      description: { type: 'string', required: true, description: 'Complete task details and acceptance criteria.' },
      blocked_by: { type: 'array', items: { type: 'string' }, description: 'Task ids that must complete first.' },
      write_scopes: {
        type: 'array',
        items: { type: 'string' },
        description: 'Advisory file or directory prefixes relative to the workspace root; no absolute paths or ".." segments. Omit or pass [] if no workspace files will be modified.',
      },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.
