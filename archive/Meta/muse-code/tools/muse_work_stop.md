---
tool: muse_work_stop
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_work_stop`

## 1. Description（模型可见描述）

Stop one runtime-owned work item by canonical Work ID, such as a launched workflow run or other long-running background work.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `work_id` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.work_stop",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "work_id": {
        "type": "string"
      }
    },
    "required": [
      "work_id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
