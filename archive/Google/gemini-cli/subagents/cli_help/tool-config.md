---
agent: cli_help
name: cli_help
harness: gemini-cli
source_path: packages/core/src/agents/cli-help-agent.ts
evidence_paths:
  - packages/core/src/agents/cli-help-agent.ts
  - packages/core/src/tools/definitions/base-declarations.ts
model: gemini-flash (dynamic alias / preview)
read_only: true
tools:
  - get_internal_docs
maxTurns: 10
maxTimeMinutes: 3
---

# `cli_help` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `cli_help` |
| Model Routing | `gemini-flash (dynamic alias / preview)` |
| Read Only | `True` |
| Allowed Tools | `get_internal_docs` |
| maxTurns | `10` |
| maxTimeMinutes | `3` |

## Input Schema

```json
{
      type: 'object',
      properties: {
        question: {
          type: 'string',
          description: 'The specific question about Gemini CLI.',
        },
      },
      required: ['question'],
    }
```

## Output Schema / Contract

```ts
CliHelpReportSchema = z.object({
  answer: z
    .string()
    .describe('The detailed answer to the user question about Gemini CLI.'),
  sources: z
    .array(z.string())
    .describe('The documentation files used to answer the question.'),
})
```
