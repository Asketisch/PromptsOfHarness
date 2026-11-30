---
tool: read_file
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `read_file`

## 1. Description（模型可见描述）

Read the contents of a text, image, pdf, video, or audio file. Each read returns at most 800 lines or 46080 bytes.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Path` | `string` | Yes | `-` | The absolute path of the file to read. |
| `StartLine` | `integer` | No | `-` | Start line to read (inclusive). Omit to read from the beginning of the file. |
| `EndLine` | `integer` | No | `-` | End line to read (inclusive). Omit to read until the end of the file, within the per-read limits. |
| `ByteOffset` | `integer` | No | `-` | Byte offset into the line range. Use to continue reading when content is truncated by the byte limit. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "read_file",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Path": {
        "type": "string",
        "description": "The absolute path of the file to read."
      },
      "StartLine": {
        "type": "integer",
        "description": "Start line to read (inclusive). Omit to read from the beginning of the file."
      },
      "EndLine": {
        "type": "integer",
        "description": "End line to read (inclusive). Omit to read until the end of the file, within the per-read limits."
      },
      "ByteOffset": {
        "type": "integer",
        "description": "Byte offset into the line range. Use to continue reading when content is truncated by the byte limit."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Path"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
