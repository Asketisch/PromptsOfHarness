---
tool: muse_edit_file
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_edit_file`

## 1. Description（模型可见描述）

```text
Replace one unique exact text match in a file admitted by the current filesystem policy. Also use this to GROW a large file in steps: match its current last line(s) and replace them with those line(s) plus more, so you never send one huge muse.write_file that can fail.
```

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `find` | `string` | Yes | `-` | Exact text to replace. |
| `path` | `string` | Yes | `-` | Path to edit. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them. |
| `replace` | `string` | Yes | `-` | Replacement text. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.edit_file",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "find": {
        "description": "Exact text to replace.",
        "type": "string"
      },
      "path": {
        "description": "Path to edit. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them.",
        "type": "string"
      },
      "replace": {
        "description": "Replacement text.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "find",
      "replace"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
