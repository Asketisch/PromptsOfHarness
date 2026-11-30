---
tool: muse_read_file
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_read_file`

## 1. Description（模型可见描述）

Read a line-numbered UTF-8 text file window, or attach a supported image or MP4/MOV video file as model-visible output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | Maximum number of text lines to return. Ignored for image and video files. Defaults to 500. |
| `offset` | `integer` | No | `-` | 1-based line number where the text read window starts. Ignored for image and video files. Defaults to 1. |
| `path` | `string` | Yes | `-` | Path of ONE regular file to read. Never a directory — a directory path fails with 'not a regular file'; list directories with the muse.bash tool instead. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.read_file",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "limit": {
        "description": "Maximum number of text lines to return. Ignored for image and video files. Defaults to 500.",
        "maximum": 2000,
        "minimum": 1,
        "type": "integer"
      },
      "offset": {
        "description": "1-based line number where the text read window starts. Ignored for image and video files. Defaults to 1.",
        "minimum": 1,
        "type": "integer"
      },
      "path": {
        "description": "Path of ONE regular file to read. Never a directory — a directory path fails with 'not a regular file'; list directories with the muse.bash tool instead. Relative paths resolve from the Active Workspace Root. Shell `cd`/`workdir` affects only that shell call and does not change this root. Absolute paths may be used only when the current filesystem policy allows them.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
