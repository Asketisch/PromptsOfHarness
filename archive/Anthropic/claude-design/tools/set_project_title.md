---
tool: set_project_title
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `set_project_title`

## 1. Description（模型可见描述）

Rename the current project. Use once you've identified a brand or product name so the project is findable in the org picker instead of sitting under a generic placeholder. No-op if the user has already named it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | `string` | Yes | `-` | New project name — short, descriptive, human-readable |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "set_project_title",
  "parameters": {
    "properties": {
      "title": {
        "description": "New project name — short, descriptive, human-readable",
        "type": "string"
      }
    },
    "required": [
      "title"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
