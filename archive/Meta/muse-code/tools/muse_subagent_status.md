---
tool: muse_subagent_status
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_status`

## 1. Description（模型可见描述）

Read subagent status from the replayable owner registry.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent_path` | `string` | No | `-` |  |
| `parent_session_id` | `string` | No | `-` |  |
| `path_prefix` | `string` | No | `-` |  |
| `status_filter` | `string` | No | `-` |  |
| `subagent_id` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_status",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "agent_path": {
        "type": "string"
      },
      "parent_session_id": {
        "type": "string"
      },
      "path_prefix": {
        "type": "string"
      },
      "status_filter": {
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
