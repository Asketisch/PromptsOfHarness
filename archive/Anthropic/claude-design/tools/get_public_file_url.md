---
tool: get_public_file_url
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `get_public_file_url`

## 1. Description（模型可见描述）

Get a publicly-fetchable URL for a file in this project. The URL is short-lived (~1h), served from a sandbox origin, and authorizes ONLY this one file — relative subresources (images/CSS/JS referenced from an HTML file) will NOT load. For an HTML design with project-relative assets, run super_inline_html (or bundle_project) first and call this on the self-contained output. Use this when an external service (e.g. Canva import) needs to fetch a project file by URL.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `project_relative_file_path` | `string` | Yes | `-` | Path to the file, relative to the project root. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "get_public_file_url",
  "parameters": {
    "properties": {
      "project_relative_file_path": {
        "description": "Path to the file, relative to the project root.",
        "type": "string"
      }
    },
    "required": [
      "project_relative_file_path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
