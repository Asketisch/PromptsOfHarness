---
tool: agent
harness: kimi-code
source_path: packages/agent-core-v2/src/features/subagent/tools/agent/agent-background-disabled.md
evidence_paths:
  - packages/agent-core-v2/src/features/subagent/tools/agent/agent-background-disabled.md
  - packages/agent-core-v2/src/features/subagent/tools/agent/agent-background-enabled.md
  - packages/agent-core-v2/src/features/subagent/tools/agent/agent.md
  - packages/agent-core-v2/src/features/subagent/tools/agent/agent.ts
  - packages/agent-core-v2/src/features/subagent/tools/agent/agentTool.ts
schema_origin: markdown-and-zod
output_contract: structured-and-rendered
---

# `agent`

## 1. Description（模型可见描述）

### agent-background-disabled

Background agent execution is disabled for this agent. Do not set `run_in_background=true` — any call that sets it is rejected before the subagent launches. Run every subagent in the foreground and wait for its result.

### agent-background-enabled

With `run_in_background=true`, the subagent runs detached and its result arrives automatically in a later turn; continue with other work or respond to the user, and never fabricate or predict the result. Use it only when you have other work to do meanwhile. When your next step needs the result, run the subagent in the foreground instead of launching it in the background and waiting on it.

### agent

Launch a subagent to handle a task in its own context.

Do not launch a subagent unless the user explicitly asks for one, including delegation, parallel agents, or a named agent type. Explicit instructions in AGENTS.md or a skill, and user-enabled multi-agent modes, also authorize launching. Large or multi-part tasks and requests for depth, thoroughness, research, or investigation do not; do that work yourself. Agent type descriptions below guide selection only after authorization. Resuming already-authorized work needs no new request. Each subagent starts cold and re-derives context, costing time and tokens.

Writing the prompt:
- Brief it like a colleague who just walked into the room: state the goal, list what you already know, hand over the specifics.
- Lookups: put exact paths or commands you already know in the prompt.
- Investigations (figure out X, find why Y): give the question, not prescribed steps — fixed steps become dead weight when the premise is wrong.
- Do not delegate understanding. If the task hinges on a file path or line number, find it yourself first and write it into the prompt.

Usage notes:
- When the task continues earlier work a subagent already did, prefer resuming that agent (pass its `resume` id) over spawning a fresh instance — the resumed agent keeps its prior context.
- A subagent's result is only visible to you, not to the user. When the user needs to see what a subagent produced, summarize the relevant parts yourself in your own reply.

Once a subagent is running, leave that scope to it: do not redo its searches or reads in parallel, and do not abandon it midway and finish the job manually. Both undo the context savings the delegation was meant to buy.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Zod `*OutputSchema` declared alongside tool definition.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
z.object({
  result: z.string().describe('Aggregated text output from the subagent'),
  usage: z
    .object({
      input: z.number().int().nonnegative(),
      output: z.number().int().nonnegative(),
      cache_read: z.number().int().nonnegative().optional(),
      cache_write: z.number().int().nonnegative().optional(),
    })
    .describe('Cumulative token usage'),
})
```

</details>
