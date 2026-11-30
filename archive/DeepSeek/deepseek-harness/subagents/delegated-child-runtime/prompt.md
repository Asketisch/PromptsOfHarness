# `subagent` Subagent Prompt

## Trigger / When to Use

Dynamic Cordis preset / scoped subagent runtime (`ctx.subagents` providers such as `spawn` and `acp`).

## System Prompt

DeepSeek Harness delegates subagents via `tool-subagent` and `ctx.subagents` providers (`spawn`, `acp`).

Each child inherits or restricts tools via `ToolRestriction`, carries `PERSONA_PREFIX_SECTION`, and tracks `delegationDepth` against `maxDepth`.

Structured subagent outputs are enforced via `structured_output` JSON Schema validation (`structured.ts`).
