---
tool: muse_work_list
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_work_list`

## 1. Description（模型可见描述）

List current background work in this session, including Monitor, Bash, Workflow and native subagents. Use this to recover a lost canonical work_id for muse.work_stop. Returns up to 100 items; pass next_after_work_id as after_work_id for the next page. stop_requested means a stop request is in progress, not that the work has terminated.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `after_work_id` | `string | null` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.work_list",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "after_work_id": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
