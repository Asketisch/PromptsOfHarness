---
agent: generalist
name: generalist
harness: gemini-cli
source_path: packages/core/src/agents/generalist-agent.ts
evidence_paths:
  - packages/core/src/agents/generalist-agent.ts
  - packages/core/src/tools/definitions/base-declarations.ts
model: inherit
read_only: false
tools: "*"
maxTurns: 20
maxTimeMinutes: 10
---

# `generalist` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `generalist` |
| Model Routing | `inherit` |
| Read Only | `False` |
| Allowed Tools | `*` |
| maxTurns | `20` |
| maxTimeMinutes | `10` |

## Input Schema

```json
{
      type: 'object',
      properties: {
        request: {
          type: 'string',
          description: 'The task or question for the generalist agent.',
        },
      },
      required: ['request'],
    }
```

## Output Schema / Contract

```ts
GeneralistAgentSchema = z.object({
  response: z.string().describe('The final response from the agent.'),
})
```
