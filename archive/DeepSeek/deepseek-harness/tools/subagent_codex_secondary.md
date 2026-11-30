---
tool: subagent_codex_secondary
harness: deepseek-harness
source_path: snapshots/session/product-subagent-both/tool-schemas.expected.json
evidence_paths:
  - snapshots/session/product-subagent-both/tool-schemas.expected.json
  - snapshots/session/product-subagent-codex/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `subagent_codex_secondary`

## 1. Description（模型可见描述）

Delegate a self-contained task to a subagent (a separate agent that works in its own context) to offload focused, independent work — research, a scoped implementation, an analysis — so it does not consume this conversation's context. The subagent returns its result, not its intermediate steps. This tool starts an independently managed subagent and immediately returns its name. If you are still online when it finishes, the runtime automatically delivers its completion notice. The notice includes the final answer unless the child sent you a message just before finishing. This backend does not accept follow-up messages.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `description` | `string` | Yes | `-` | A short (3-5 word) description of the delegated task, for display. Use the language of the user's current request. |
| `name` | `string` | No | `-` | Optional short name for the subagent, unique among the subagents you create: lower-case letters, digits, and hyphens, starting with a letter, at most 32 characters; lead is reserved for the root agent. Omitted names default to agent-1, agent-2, and so on. |
| `prompt` | `string` | Yes | `-` | The complete, self-contained task for the subagent. It does not share this conversation's context, so include everything it needs. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "description": {
      "type": "string",
      "description": "A short (3-5 word) description of the delegated task, for display. Use the language of the user's current request."
    },
    "name": {
      "type": "string",
      "description": "Optional short name for the subagent, unique among the subagents you create: lower-case letters, digits, and hyphens, starting with a letter, at most 32 characters; lead is reserved for the root agent. Omitted names default to agent-1, agent-2, and so on."
    },
    "prompt": {
      "type": "string",
      "description": "The complete, self-contained task for the subagent. It does not share this conversation's context, so include everything it needs."
    }
  },
  "required": [
    "description",
    "prompt"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/product-subagent-both/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/product-subagent-codex/tool-schemas.expected.json`.
