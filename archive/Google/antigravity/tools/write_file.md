---
tool: write_file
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

# `write_file`

## 1. Description（模型可见描述）

Create a new file with the given contents, or append to an existing file when Append is true. Parent directories are created automatically. Fails if the file already exists unless Overwrite or Append is true. When creating an artifact, always provide ArtifactMetadata. When creating non-artifact files, do not provide it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Path` | `string` | Yes | `-` | The absolute path of the file to create. |
| `Content` | `string` | Yes | `-` | The full contents to write to the file. |
| `Overwrite` | `boolean` | No | `-` | Whether to overwrite an existing file, replacing its entire contents. |
| `Append` | `boolean` | No | `-` | Whether to append Content to the end of the file (creating the file if it does not exist). Cannot be combined with Overwrite=true. |
| `ArtifactMetadata` | `object` | No | `-` | Metadata that defines artifact properties. ONLY provide when creating an artifact file in the artifact directory. Omit this field when creating non-artifact files. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "write_file",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Path": {
        "type": "string",
        "minLength": 1,
        "description": "The absolute path of the file to create."
      },
      "Content": {
        "type": "string",
        "description": "The full contents to write to the file."
      },
      "Overwrite": {
        "type": "boolean",
        "description": "Whether to overwrite an existing file, replacing its entire contents."
      },
      "Append": {
        "type": "boolean",
        "description": "Whether to append Content to the end of the file (creating the file if it does not exist). Cannot be combined with Overwrite=true."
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
        "description": "Metadata that defines artifact properties. ONLY provide when creating an artifact file in the artifact directory. Omit this field when creating non-artifact files."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Path",
      "Content"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
