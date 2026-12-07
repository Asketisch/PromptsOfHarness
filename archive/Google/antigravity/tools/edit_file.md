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
1. For one change, set Target and Replacement. To change several separate places in the same file, set Edits to a list of {Target, Replacement} pairs instead and make them all in one call.
2. Target must exactly match existing file text, including whitespace. Replacement must be a complete drop-in replacement for the Target. No line numbers are needed.
3. If a Target appears multiple times in the file, every occurrence is replaced. To change only one, include enough surrounding lines to make the Target unique.
4. Every Target in Edits is located in the file as it is before the call, so edits must not overlap or build on each other; to change neighboring text, put it in one edit. If any edit fails, no edits are applied and every failing edit is reported.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Path` | `string` | Yes | `-` | The absolute path of the file to modify. |
| `Target` | `string` | No | `-` | The exact string to be replaced, including whitespace. If it appears multiple times in the file, every occurrence is replaced. Required unless Edits is set. |
| `Replacement` | `string` | No | `-` | The content to replace the Target with. Use an empty string to delete the Target. Required unless Edits is set. |
| `Edits` | `array` | No | `-` | Several edits to make in this file in one call, instead of Target and Replacement. Every Target is located in the file as it is before this call, so edits must not overlap. If any edit fails, none are applied and every failing edit is reported. |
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
        "description": "The exact string to be replaced, including whitespace. If it appears multiple times in the file, every occurrence is replaced. Required unless Edits is set."
      },
      "Replacement": {
        "type": "string",
        "description": "The content to replace the Target with. Use an empty string to delete the Target. Required unless Edits is set."
      },
      "Edits": {
        "items": {
          "properties": {
            "Target": {
              "type": "string",
              "minLength": 1,
              "description": "The exact string to be replaced, including whitespace. Every occurrence in the file is replaced."
            },
            "Replacement": {
              "type": "string",
              "description": "The content to replace this Target with. Use an empty string to delete it."
            }
          },
          "additionalProperties": false,
          "type": "object",
          "required": [
            "Target",
            "Replacement"
          ]
        },
        "type": "array",
        "description": "Several edits to make in this file in one call, instead of Target and Replacement. Every Target is located in the file as it is before this call, so edits must not overlap. If any edit fails, none are applied and every failing edit is reported."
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
      "Path"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
