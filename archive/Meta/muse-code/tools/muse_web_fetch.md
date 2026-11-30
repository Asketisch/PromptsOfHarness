---
tool: muse_web_fetch
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_web_fetch`

## 1. Description（模型可见描述）

Fetch and return the processed contents of a web page.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | HTTP or HTTPS URL to fetch. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.web_fetch",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "url": {
        "description": "HTTP or HTTPS URL to fetch.",
        "type": "string"
      }
    },
    "required": [
      "url"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
