---
tool: Read
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `Read`

## 1. Description（模型可见描述）

**Description:**

Reads a file on your own computer (the box), the same filesystem Shell and CopyToBox act on. This is your default surface, including your own files under `/home/box`.

Text files include line numbers and support offset/limit paging. Image files (jpeg/jpg, png, gif, webp) are returned inline so you can see them. PDF files are converted to text.

Omit machineId to read from your box. To read from one of the user's computers instead, call ListMachines and pass its machineId. A machine-targeted read uses that computer's filesystem and requires the user's local-tool approval.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | The number of lines to read. Only provide if the file is too large to read at once. |
| `machineId` | `string` | No | `-` | Registered machine identifier. |
| `offset` | `integer` | No | `-` | The line number to start reading from. Positive values are 1-indexed from the start of the file. Negative values count backwards from the end (e.g. -1 is the last line). Only provide if the file is too large to read at once. |
| `path` | `string` | Yes | `-` | The absolute path of the file to read. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "limit": {
      "description": "The number of lines to read. Only provide if the file is too large to read at once.",
      "type": "integer"
    },
    "machineId": {
      "description": "Registered machine identifier.",
      "type": "string"
    },
    "offset": {
      "description": "The line number to start reading from. Positive values are 1-indexed from the start of the file. Negative values count backwards from the end (e.g. -1 is the last line). Only provide if the file is too large to read at once.",
      "type": "integer"
    },
    "path": {
      "description": "The absolute path of the file to read.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
