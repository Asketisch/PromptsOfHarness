---
agent: codebase_investigator
name: codebase_investigator
harness: gemini-cli
source_path: packages/core/src/agents/codebase-investigator.ts
evidence_paths:
  - packages/core/src/agents/codebase-investigator.ts
  - packages/core/src/tools/definitions/base-declarations.ts
model: gemini-flash (dynamic alias / preview)
read_only: true
tools:
  - list_directory
  - read_file
  - glob
  - grep_search
maxTurns: 50
maxTimeMinutes: 10
---

# `codebase_investigator` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `codebase_investigator` |
| Model Routing | `gemini-flash (dynamic alias / preview)` |
| Read Only | `True` |
| Allowed Tools | `list_directory`, `read_file`, `glob`, `grep_search` |
| maxTurns | `50` |
| maxTimeMinutes | `10` |

## Input Schema

```json
{
        type: 'object',
        properties: {
          objective: {
            type: 'string',
            description: `A comprehensive and detailed description of the user's ultimate goal.
          You must include original user's objective as well as questions and any extra context and questions you may have.`,
          },
        },
        required: ['objective'],
      }
```

## Output Schema / Contract

```ts
CodebaseInvestigationReportSchema = z.object({
  SummaryOfFindings: z
    .string()
    .describe(
      "A summary of the investigation's conclusions and insights for the main agent.",
    ),
  ExplorationTrace: z
    .array(z.string())
    .describe(
      'A step-by-step list of actions and tools used during the investigation.',
    ),
  RelevantLocations: z
    .array(
      z.object({
        FilePath: z.string(),
        Reasoning: z.string(),
        KeySymbols: z.array(z.string()),
      }),
    )
    .describe('A list of relevant files and the key symbols within them.'),
})
```
