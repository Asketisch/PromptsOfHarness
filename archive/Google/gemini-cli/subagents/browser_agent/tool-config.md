---
agent: browser_agent
name: browser_agent
harness: gemini-cli
source_path: packages/core/src/agents/browser/browserAgentDefinition.ts
evidence_paths:
  - packages/core/src/agents/browser/browserAgentDefinition.ts
  - packages/core/src/tools/definitions/base-declarations.ts
model: gemini-flash (dynamic alias / preview)
read_only: false
maxTurns: 50
maxTimeMinutes: 10
---

# `browser_agent` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `browser_agent` |
| Model Routing | `gemini-flash (dynamic alias / preview)` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
| maxTurns | `50` |
| maxTimeMinutes | `10` |

## Input Schema

```json
{
        type: 'object',
        properties: {
          task: {
            type: 'string',
            description: 'The task to perform in the browser.',
          },
        },
        required: ['task'],
      }
```

## Output Schema / Contract

```ts
BrowserTaskResultSchema = z.object({
  success: z.boolean().describe('Whether the task was completed successfully'),
  summary: z
    .string()
    .describe('A summary of what was accomplished or what went wrong'),
  data: z
    .unknown()
    .optional()
    .describe('Optional extracted data from the task'),
})
```
