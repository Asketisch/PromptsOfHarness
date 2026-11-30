---
tool: muse_cron_delete
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_cron_delete`

## 1. Description（模型可见描述）

Cancel a scheduled job by its id (from muse.cron_create/muse.cron_list).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `string` | Yes | `-` | Job id to cancel. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.cron_delete",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "id": {
        "description": "Job id to cancel.",
        "type": "string"
      }
    },
    "required": [
      "id"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
