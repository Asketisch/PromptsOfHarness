---
tool: CopyFromBox
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `CopyFromBox`

## 1. Description（模型可见描述）

**Description:**

Copy a file from your box out to the user's computer, verbatim. Use this to hand the user a file you generated or downloaded in the box (a spreadsheet, report, log, archive, anything) by placing it on their selected computer where machine-targeted Shell, their editor, and apps can reach it. Any type or size; the bytes are copied exactly (no truncation, binaries are safe). This is for putting a file ON their disk; to instead show a file inline in chat (an image, a video, or a downloadable attachment) use SendToUser with the box path. Give the box_path of the file and its machineId; it lands under its own name in that computer's working directory by default, or at a computer_path you choose.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `box_path` | `string` | Yes | `-` | Path of the file in your box to push out. Absolute (e.g. /workspace/report.pdf) or relative to /workspace. Any file type and any size; copied verbatim. Expand any glob in Shell first and pass a concrete path. |
| `computer_path` | `string` | No | `-` | Destination path on the selected user's computer. Absolute, or relative to that computer's working directory. Omit to land it under its original filename in that directory. |
| `machineId` | `string` | Yes | `-` | Registered machine identifier. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "box_path": {
      "description": "Path of the file in your box to push out. Absolute (e.g. /workspace/report.pdf) or relative to /workspace. Any file type and any size; copied verbatim. Expand any glob in Shell first and pass a concrete path.",
      "minLength": 1,
      "type": "string"
    },
    "computer_path": {
      "description": "Destination path on the selected user's computer. Absolute, or relative to that computer's working directory. Omit to land it under its original filename in that directory.",
      "minLength": 1,
      "type": "string"
    },
    "machineId": {
      "description": "Registered machine identifier.",
      "type": "string"
    }
  },
  "required": [
    "box_path",
    "machineId"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
