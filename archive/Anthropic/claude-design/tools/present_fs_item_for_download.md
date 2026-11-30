---
tool: present_fs_item_for_download
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `present_fs_item_for_download`

## 1. Description（模型可见描述）

Present a file, folder, or the whole project, as a downloadable file to the user. A clickable download card will appear in the chat. If the path is a folder, will be turned into a zip file.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `label` | `string` | No | `-` | Display label for the download card (defaults to item name or "Project") |
| `origin` | `string` | No | `-` | Optional telemetry tag naming the export flow that produced this download. Omit for direct user requests; skill prompts set this explicitly when the download is a fallback for another flow (e.g. "canva_fallback"). |
| `path` | `string` | No | `-` | Folder or file path relative to project root. Omit or use "" to download the entire project. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "present_fs_item_for_download",
  "parameters": {
    "properties": {
      "label": {
        "description": "Display label for the download card (defaults to item name or "Project")",
        "type": "string"
      },
      "origin": {
        "description": "Optional telemetry tag naming the export flow that produced this download. Omit for direct user requests; skill prompts set this explicitly when the download is a fallback for another flow (e.g. "canva_fallback").",
        "type": "string"
      },
      "path": {
        "description": "Folder or file path relative to project root. Omit or use "" to download the entire project.",
        "type": "string"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
