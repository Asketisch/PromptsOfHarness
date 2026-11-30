---
tool: finding
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/finding/finding.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/finding/finding.md
  - packages/agent-core-v2/src/features/tower/tools/finding/finding.ts
  - packages/agent-core-v2/src/features/tower/tools/finding/findingTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `finding`

## 1. Description（模型可见描述）

File a structured finding (bug / improve / vuln / idea) into .tower/comms/findings/ for the tower to route.

Use this for anything notable OUTSIDE your mission scope — fixing it directly would violate scope isolation. Include enough detail that another agent can act on it without re-discovering the context.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `enum (bug, improve, vuln, idea)` | Yes | `-` | Finding category |
| `title` | `string` | Yes | `-` | Short finding title |
| `severity` | `enum (low, medium, high, critical)` | No | `-` |  |
| `summary` | `string` | Yes | `-` | What was found, in a sentence or two |
| `location` | `string` | No | `-` | File/symbol the finding concerns |
| `details` | `string` | Yes | `-` | Full details: evidence, reproduction, impact |
| `suggested_fix` | `string` | Yes | `-` | What you would do about it |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    type: z.enum(['bug', 'improve', 'vuln', 'idea']).describe('Finding category'),
    title: z.string().describe('Short finding title'),
    severity: z.enum(['low', 'medium', 'high', 'critical']).optional(),
    summary: z.string().describe('What was found, in a sentence or two'),
    location: z.string().optional().describe('File/symbol the finding concerns'),
    details: z.string().describe('Full details: evidence, reproduction, impact'),
    suggested_fix: z.string().describe('What you would do about it'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
