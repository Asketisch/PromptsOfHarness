---
tool: edit_file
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

# `edit_file`

## 1. Description（模型可见描述）

Use this tool to edit an existing file. Follow these rules:
1. Use this tool for a single contiguous block of edits. To edit multiple non-adjacent regions, make separate calls.
2. Target must exactly match existing file text, including whitespace. Replacement must be a complete drop-in replacement for the Target.
3. If Target appears multiple times in the file, every occurrence is replaced.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Path` | `string` | Yes | `-` | The absolute path of the file to modify. |
| `Target` | `string` | Yes | `-` | The exact string to be replaced. This must be the exact character-sequence to be replaced, including whitespace. Be very careful to include any leading whitespace otherwise this will not work at all. If the string appears multiple times in the file, every occurrence is replaced. |
| `Replacement` | `string` | Yes | `-` | The content to replace the target with. Leave empty to delete the target. |
| `ArtifactMetadata` | `object` | No | `-` | Metadata updates if updating an artifact file in the artifact directory. Omit this field when editing non-artifact files. Should be updated if the content is changing meaningfully. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "edit_file",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Path": {
        "type": "string",
        "minLength": 1,
        "description": "The absolute path of the file to modify."
      },
      "Target": {
        "type": "string",
        "minLength": 1,
        "description": "The exact string to be replaced. This must be the exact character-sequence to be replaced, including whitespace. Be very careful to include any leading whitespace otherwise this will not work at all. If the string appears multiple times in the file, every occurrence is replaced."
      },
      "Replacement": {
        "type": "string",
        "description": "The content to replace the target with. Leave empty to delete the target."
      },
      "ArtifactMetadata": {
        "properties": {
          "Summary": {
            "type": "string",
            "description": "Detailed multi-line summary of the artifact's contents and purpose."
          },
          "UserFacing": {
            "type": "boolean",
            "description": "Whether this artifact should be presented to the user."
          },
          "RequestFeedback": {
            "type": "boolean",
            "description": "Whether to request user feedback on this artifact if its contents are executable (e.g., a plan). The user is given a 'Proceed' button to execute it."
          }
        },
        "additionalProperties": false,
        "type": "object",
        "required": [
          "Summary",
          "UserFacing",
          "RequestFeedback"
        ],
        "description": "Metadata updates if updating an artifact file in the artifact directory. Omit this field when editing non-artifact files. Should be updated if the content is changing meaningfully."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Path",
      "Target",
      "Replacement"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
