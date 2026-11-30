---
tool: list_resources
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

# `list_resources`

## 1. Description（模型可见描述）

Lists the available resources from an MCP server.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ServerName` | `string` | Yes | `-` | Name of the server to list available resources from. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "list_resources",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "ServerName": {
        "type": "string",
        "minLength": 1,
        "description": "Name of the server to list available resources from."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "ServerName"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
