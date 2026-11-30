---
tool: search_web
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

# `search_web`

## 1. Description（模型可见描述）

Performs a web search for a given query. Returns a summary of relevant information along with URL citations.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` |  |
| `domain` | `string` | No | `-` | Optional domain to recommend the search prioritize |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "search_web",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "query": {
        "type": "string"
      },
      "domain": {
        "type": "string",
        "description": "Optional domain to recommend the search prioritize"
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "query"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
