---
tool: muse_subagent_read_result
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_read_result`

## 1. Description（模型可见描述）

Read a bounded result envelope and artifact refs. Pass the spawn-returned subagent_id or exact agent_path.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_path` | `string` | No | `-` |  |
| `artifact_ref` | `string` | No | `-` |  |
| `attempt_ref` | `string` | No | `-` |  |
| `result_cursor` | `string` | No | `-` |  |
| `subagent_id` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_read_result",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "agent_path": {
        "type": "string"
      },
      "artifact_ref": {
        "type": "string"
      },
      "attempt_ref": {
        "type": "string"
      },
      "result_cursor": {
        "type": "string"
      },
      "subagent_id": {
        "type": "string"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
