---
tool: team_task_update
harness: deepseek-harness
source_path: packages/team/tool-agent-team/src/index.ts
evidence_paths:
  - packages/team/tool-agent-team/src/index.ts
  - snapshots/session/team-targets/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `team_task_update`

## 1. Description（模型可见描述）

Compare-and-set a shared task action using the latest revision from team_task_get or team_task_list.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task_id` | `string` | Yes | `-` | Shared task id. |
| `expected_revision` | `integer` | Yes | `-` | Current task revision used as the CAS precondition. |
| `action` | `string` | Yes | `-` | Task transition to apply. |
| `subject` | `string` | No | `-` | Replacement title for edit. |
| `description` | `string` | No | `-` | Replacement details for edit. |
| `blocked_by` | `array` | No | `-` | Complete blocker list for set_dependencies. |
| `write_scopes` | `array` | No | `-` | Replacement workspace-relative write scopes for edit. Omit to keep current scopes; [] clears them. |
| `owner` | `string` | No | `-` | Agent name of the root or any continuable descendant for root-only reassign; omit to unassign. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      task_id: { type: 'string', required: true, description: 'Shared task id.' },
      expected_revision: { type: 'integer', required: true, description: 'Current task revision used as the CAS precondition.' },
      action: {
        type: 'string',
        required: true,
        enum: ['claim', 'release', 'edit', 'set_dependencies', 'complete', 'reopen', 'reassign', 'delete'],
        description: 'Task transition to apply.',
      },
      subject: { type: 'string', description: 'Replacement title for edit.' },
      description: { type: 'string', description: 'Replacement details for edit.' },
      blocked_by: { type: 'array', items: { type: 'string' }, description: 'Complete blocker list for set_dependencies.' },
      write_scopes: { type: 'array', items: { type: 'string' }, description: 'Replacement workspace-relative write scopes for edit. Omit to keep current scopes; [] clears them.' },
      owner: { type: 'string', description: 'Agent name of the root or any continuable descendant for root-only reassign; omit to unassign.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.
