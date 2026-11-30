---
tool: read_resource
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

# `read_resource`

## 1. Description（模型可见描述）

Retrieves a specified resource's contents.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ServerName` | `string` | No | `-` | Name of the server to read the resource from. |
| `Uri` | `string` | No | `-` | Unique identifier for the resource. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "read_resource",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "ServerName": {
        "type": "string",
        "description": "Name of the server to read the resource from."
      },
      "Uri": {
        "type": "string",
        "description": "Unique identifier for the resource."
      }
    },
    "additionalProperties": false,
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
