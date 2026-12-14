---
tool: Edit
harness: glm-leaks
source_path: GLM/glm-5.4.md
evidence_paths:
  - GLM/glm-5.4.md
  - GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - glm-5.4
  - zcode-desktop
---

# `Edit`

## 1. Description（模型可见描述）

Performs exact string replacement in a file.

- You must Read the file in this conversation before editing, or the call will fail.
- `old_string` must match the file exactly, including indentation, and be unique — the edit fails otherwise. Strip the Read line prefix (line number + tab) before matching.
- `replace_all: true` replaces every occurrence instead.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to modify |
| `old_string` | `string` | Yes | `-` | The text to replace |
| `new_string` | `string` | Yes | `-` | The text to replace it with (must be different from old_string) |
| `replace_all` | `boolean` | No | `false` | Replace all occurrences of old_string (default false) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "file_path": {
      "description": "The absolute path to the file to modify",
      "type": "string"
    },
    "old_string": {
      "description": "The text to replace",
      "type": "string"
    },
    "new_string": {
      "description": "The text to replace it with (must be different from old_string)",
      "type": "string"
    },
    "replace_all": {
      "description": "Replace all occurrences of old_string (default false)",
      "default": false,
      "type": "boolean"
    }
  },
  "required": [
    "file_path",
    "old_string",
    "new_string"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
