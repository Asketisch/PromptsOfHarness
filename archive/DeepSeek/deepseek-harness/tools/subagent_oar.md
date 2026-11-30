---
tool: subagent_oar
harness: deepseek-harness
source_path: snapshots/session/product-subagent-oar/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `subagent_oar`

## 1. Description（模型可见描述）

Delegate a self-contained task to a configured external agent. Choose its runtime for each call. The child works in its own context and does not see this conversation. This tool returns the child's name; a later completion notice includes its final answer. The child does not accept follow-up messages. Start independent tasks together and continue useful work while they run. When only waiting for their results remains, end your turn instead of polling.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `runtime` | `string (`codex`, `claude`)` | Yes | `-` | Configured external runtime for this task. |
| `description` | `string` | Yes | `-` | A short description of the delegated task, for display. |
| `name` | `string` | No | `-` | Optional short name for the subagent, unique among the subagents you create: lower-case letters, digits, and hyphens, starting with a letter, at most 32 characters; lead is reserved for the root agent. Omitted names default to agent-1, agent-2, and so on. |
| `prompt` | `string` | Yes | `-` | The complete, self-contained task. Include all context the external agent needs. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "runtime": {
      "type": "string",
      "description": "Configured external runtime for this task.",
      "enum": [
        "codex",
        "claude"
      ]
    },
    "description": {
      "type": "string",
      "description": "A short description of the delegated task, for display."
    },
    "name": {
      "type": "string",
      "description": "Optional short name for the subagent, unique among the subagents you create: lower-case letters, digits, and hyphens, starting with a letter, at most 32 characters; lead is reserved for the root agent. Omitted names default to agent-1, agent-2, and so on."
    },
    "prompt": {
      "type": "string",
      "description": "The complete, self-contained task. Include all context the external agent needs."
    }
  },
  "required": [
    "runtime",
    "description",
    "prompt"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/product-subagent-oar/tool-schemas.expected.json`.
