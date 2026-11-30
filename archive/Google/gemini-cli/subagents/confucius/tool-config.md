---
agent: confucius
name: confucius
harness: gemini-cli
source_path: packages/core/src/agents/skill-extraction-agent.ts
evidence_paths:
  - packages/core/src/agents/skill-extraction-agent.ts
  - packages/core/src/tools/definitions/base-declarations.ts
model: gemini-flash (dynamic alias / preview)
read_only: false
tools:
  - activate_skill
  - read_file
  - write_file
  - replace
  - list_directory
  - glob
  - grep_search
maxTurns: 30
maxTimeMinutes: 30
---

# `confucius` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `confucius` |
| Model Routing | `gemini-flash (dynamic alias / preview)` |
| Read Only | `False` |
| Allowed Tools | `activate_skill`, `read_file`, `write_file`, `replace`, `list_directory`, `glob`, `grep_search` |
| maxTurns | `30` |
| maxTimeMinutes | `30` |

## Input Schema

```json
{
      type: 'object',
      properties: {
        request: {
          type: 'string',
          description: 'The extraction task to perform.',
        },
      },
      required: ['request'],
    }
```

## Output Schema / Contract

```ts
SkillExtractionSchema = z.object({
  response: z
    .string()
    .describe('A summary of the memories or skills extracted or updated.'),
})
```
