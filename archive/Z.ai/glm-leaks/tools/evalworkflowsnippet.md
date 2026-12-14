---
tool: EvalWorkflowSnippet
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `EvalWorkflowSnippet`

## 1. Description（模型可见描述）

Compile and run a small dynamic-workflow TypeScript snippet synchronously, against the same compiler, sandbox and world-read execution path a real run uses. It is the test bench for workflow authoring: check a parser against real command output, see what a glob actually returns, or exercise a gate predicate on real repository state before putting it in a CreateWorkflow script. No agent()/report(); nothing persists; the result comes back in this call.

Load the `dynamic-workflows` skill with the Skill tool first: it carries the snippet facade and the rules. The call is refused until that skill has been loaded in this session. Pass `code` (inline) or `path` (a file holding the snippet), never both.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `code` | `string` | No | `-` | The snippet, inline. This OR `path`, never both. |
| `path` | `string` | No | `-` | A file holding the snippet, read whole. This OR `code`, never both. |
| `timeoutMs` | `integer` | No | `-` | Wall clock for the whole snippet, in ms. Default 60000, at most 600000. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "code": {
      "type": "string",
      "minLength": 1,
      "description": "The snippet, inline. This OR `path`, never both."
    },
    "path": {
      "type": "string",
      "minLength": 1,
      "description": "A file holding the snippet, read whole. This OR `code`, never both."
    },
    "timeoutMs": {
      "type": "integer",
      "minimum": 1000,
      "maximum": 600000,
      "description": "Wall clock for the whole snippet, in ms. Default 60000, at most 600000."
    }
  },
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
