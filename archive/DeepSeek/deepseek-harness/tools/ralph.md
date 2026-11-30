---
tool: ralph
harness: deepseek-harness
source_path: packages/experimental/tool-ralph/src/index.ts
evidence_paths:
  - packages/experimental/tool-ralph/src/index.ts
  - snapshots/session/ralph-loop/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `ralph`

## 1. Description（模型可见描述）

### tool-ralph

The immutable completion objective for every fresh Ralph round.

### Replay (ralph-loop)

Run a foreground fresh-agent Ralph loop toward one immutable objective. Use only when the direct human explicitly asks for Ralph or fresh-agent iteration. Each round opens a new child with no parent conversation or prior child session; the shared workspace is long-term memory, and only a bounded structured report crosses rounds. The call returns when a worker reports completion or a concrete blocker, or at the round limit. Ordinary long-running same-session work belongs to goal tools.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `objective` | `string` | Yes | `-` | The immutable completion objective for every fresh Ralph round. |
| `maxRounds` | `number` | No | `-` | Optional positive safe-integer round cap, bounded by the deployment ceiling. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      objective: {
        type: 'string',
        required: true,
        description: 'The immutable completion objective for every fresh Ralph round.',
      },
      maxRounds: {
        type: 'number',
        description: 'Optional positive safe-integer round cap, bounded by the deployment ceiling.',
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
        properties: RALPH_OUTPUT_PROPERTIES,
      },
      render: (_args, value) => [{
        type: 'text',
        text: renderResult(value.result as unknown as RalphRunResult, resolved.maxResultChars),
      }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

Section `tool:ralph` (`packages/experimental/tool-ralph/src/index.ts`):

Use the ralph tool ONLY when the direct human explicitly asks for a Ralph loop or fresh-agent iterative execution. Each Ralph round starts a fresh child with no conversation seed and uses the shared workspace as durable memory. Completion and blockers are worker reports, not independent evaluation. Use same-session goal tools for ordinary long-running objectives, and plain subagents or workflows for bounded delegation and fan-out.

- Included in initial session snapshot `snapshots/session/ralph-loop/tool-schemas.expected.json`.
