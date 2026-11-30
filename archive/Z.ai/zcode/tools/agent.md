---
tool: agent
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/agent.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/agent.ts
  - apps/zcode-cli/packages/contracts/src/tools/agent.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `agent`

## 1. Description（模型可见描述）

The ID of the async agent

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `description` | `string` | Yes | `-` | A short (3-5 word) description of the task |
| `prompt` | `string` | Yes | `-` | The task for the agent to perform |
| `subagent_type` | `string` | No | `-` | The type of specialized agent to use for this task |
| `run_in_background` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  description: z.string().describe("A short (3-5 word) description of the task"),
  prompt: z.string().describe("The task for the agent to perform"),
  subagent_type: z
    .string()
    .optional()
    .describe("The type of specialized agent to use for this task"),
  // subagent 模型由 Settings / Markdown profile 统一决定；若把调用级
  // model 暴露给父模型，历史 tool call 会持续生成旧 override 并覆盖当前配置。
})

// Extended:
AgentInputSchema.extend({
  run_in_background: z
    .boolean()
    .optional()
    .describe(
      "Set to true to run this agent in the background. You will be notified when it completes.",
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatSubagentHandback()`, `formatAgentContinuation()`, `formatAgentUsage()`, `formatAgentFailureForModel()`, `formatAgentOutputForModel()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const AgentCompletedOutputSchema = z
  .object({
    status: z.literal("completed"),
    agentId: z.string(),
    agentType: z.string(),
    description: z.string(),
    prompt: z.string(),
    content: z.array(AgentTextContentBlockSchema),
    totalToolUseCount: z.number().int().nonnegative(),
    totalDurationMs: z.number().int().nonnegative(),
    totalTokens: z.number().int().nonnegative().optional(),
    usage: z.record(z.string(), z.unknown()).optional(),
  })
  .strict();
```

</details>
