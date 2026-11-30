---
tool: muse_create_goal
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_create_goal`

## 1. Description（模型可见描述）

Start a session goal only when requested. Fails if this session already has an unfinished goal; the failure message names the way out.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `objective` | `string` | Yes | `-` | The concrete goal to keep working toward. |
| `token_budget` | `integer` | No | `-` | Optional positive token budget for this goal. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.create_goal",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "objective": {
        "description": "The concrete goal to keep working toward.",
        "type": "string"
      },
      "token_budget": {
        "description": "Optional positive token budget for this goal.",
        "type": "integer"
      }
    },
    "required": [
      "objective"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
