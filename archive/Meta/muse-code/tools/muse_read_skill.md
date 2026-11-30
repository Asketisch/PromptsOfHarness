---
tool: muse_read_skill
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_read_skill`

## 1. Description（模型可见描述）

Read one available SKILL.md body as a tool result.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | `-` | Skill name, id, or display path from the skills catalog. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.read_skill",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "name": {
        "description": "Skill name, id, or display path from the skills catalog.",
        "type": "string"
      }
    },
    "required": [
      "name"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
