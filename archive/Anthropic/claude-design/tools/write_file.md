---
tool: write_file
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `write_file`

## 1. Description（模型可见描述）

Write content to a file. Creates the file if it does not exist, overwrites if it does.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `asset` | `string` | No | `-` | Register this file as a version of the named asset in the review manifest |
| `content` | `string` | No | `-` | Full file content to write |
| `content_type` | `string` | No | `-` | MIME type. Default: guessed from extension |
| `path` | `string` | No | `-` | File path relative to project root |
| `subtitle` | `string` | No | `-` | Short description of this version (e.g. "Indigo primary, slate neutrals"). Ignored in design-system projects — card presentation comes from @dsCard markers. |
| `viewport` | `number` | No | `-` | Ignored in design-system projects — use the @dsCard marker viewport instead. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "write_file",
  "parameters": {
    "properties": {
      "asset": {
        "description": "Register this file as a version of the named asset in the review manifest",
        "type": "string"
      },
      "content": {
        "description": "Full file content to write",
        "type": "string"
      },
      "content_type": {
        "description": "MIME type. Default: guessed from extension",
        "type": "string"
      },
      "path": {
        "description": "File path relative to project root",
        "type": "string"
      },
      "subtitle": {
        "description": "Short description of this version (e.g. "Indigo primary, slate neutrals"). Ignored in design-system projects — card presentation comes from @dsCard markers.",
        "type": "string"
      },
      "viewport": {
        "description": "Ignored in design-system projects — use the @dsCard marker viewport instead.",
        "properties": {
          "height": {
            "description": "Intended height cap in px",
            "type": "number"
          },
          "width": {
            "description": "Design width in px",
            "type": "number"
          }
        },
        "required": [
          "width"
        ],
        "type": "object"
      }
    },
    "required": [
      "path",
      "content"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
