---
tool: interrupt_agent
harness: deepseek-harness
source_path: packages/subagent/tool-subagent-control/src/index.ts
evidence_paths:
  - packages/subagent/tool-subagent-control/src/index.ts
  - snapshots/session/team-targets/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `interrupt_agent`

## 1. Description（模型可见描述）

### tool-subagent-control

Ask a subagent to stop its current work. This call returns without waiting for it to stop.

### Replay (team-targets)

Ask a subagent to stop its current work. This call returns without waiting for it to stop. You can continue a local subagent's conversation later with send_message. External executions stop permanently and cannot receive follow-ups. Subagents it started will keep running.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent` | `string` | Yes | `-` | The name of an agent created under you: your direct child or a deeper descendant. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      agent: {
        type: 'string',
        required: true,
        description: 'The name of an agent created under you: your direct child or a deeper descendant.',
      },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        type: 'object',
        additionalProperties: false,
        properties: {
          accepted: { type: 'boolean', required: true },
        },
      },
      render: (args, _value) => [{
        type: 'text',
        text: `interrupt requested for agent ${args.agent}`,
      }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.
