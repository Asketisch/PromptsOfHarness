---
tool: muse_write_file
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_write_file`

## 1. Description（模型可见描述）

Create or overwrite a complete UTF-8 file admitted by the current filesystem policy. For a LARGE file, write a small first chunk here and then grow it with muse.edit_file — one huge write can exceed a single model response and fail to send.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `content` | `string` | Yes | `-` | Complete UTF-8 file content to write. Keep it modest; for a large file write a first chunk and append the rest with muse.edit_file, since one very large content value can fail to send. |
| `path` | `string` | Yes | `-` | Path to create or overwrite. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.write_file",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "content": {
        "description": "Complete UTF-8 file content to write. Keep it modest; for a large file write a first chunk and append the rest with muse.edit_file, since one very large content value can fail to send.",
        "type": "string"
      },
      "path": {
        "description": "Path to create or overwrite. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "content"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
