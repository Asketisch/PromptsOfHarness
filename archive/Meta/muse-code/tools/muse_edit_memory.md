---
tool: muse_edit_memory
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_edit_memory`

## 1. Description（模型可见描述）

Replace one exact string in local Markdown memory. The edit fails unless old_str appears exactly once; use muse.add_memory to append new content.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `new_str` | `string` | Yes | `-` | Replacement text. May be empty. |
| `old_str` | `string` | Yes | `-` | Exact text to replace. Must match exactly once. |
| `path` | `string` | Yes | `-` | Relative Markdown path under the selected memory scope root. |
| `scope` | `string (`personal`, `personal_project`, `project`)` | No | `-` | Memory scope. Defaults to personal_project. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.edit_memory",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "new_str": {
        "description": "Replacement text. May be empty.",
        "type": "string"
      },
      "old_str": {
        "description": "Exact text to replace. Must match exactly once.",
        "type": "string"
      },
      "path": {
        "description": "Relative Markdown path under the selected memory scope root.",
        "type": "string"
      },
      "scope": {
        "description": "Memory scope. Defaults to personal_project.",
        "enum": [
          "personal",
          "personal_project",
          "project"
        ],
        "type": "string"
      }
    },
    "required": [
      "path",
      "old_str",
      "new_str"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
