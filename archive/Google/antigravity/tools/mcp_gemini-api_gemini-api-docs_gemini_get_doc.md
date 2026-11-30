---
tool: mcp_gemini-api_gemini-api-docs_gemini_get_doc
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

# `mcp_gemini-api_gemini-api-docs_gemini_get_doc`

## 1. Description（模型可见描述）

This is a tool from the gemini-api_gemini-api-docs MCP server.  
Retrieve the full content of a documentation page by its chunk_id (returned by search_docs). Each chunk is self-contained — do NOT set context on your first read. Only use context=1..3 if, after reading, you find the chunk references adjacent sections you need.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `chunk_id` | `string` | Yes | `-` | The exact ID of the chunk to retrieve, as returned by search_docs (e.g., 'guides/retries.md#backoff-strategy'). |
| `context` | `integer` | No | `0` | Number of adjacent chunks to include before and after the target chunk. Default 0 (recommended). Chunks are self-contained; only increase after an initial read if you need broader page context. |
| `toolSummary` | `string` | Yes | `-` | Brief 2-5 word noun phrase describing the specific task. Capitalize like a sentence. Some examples: 'Directory analysis', 'Web search', 'Git status check', 'Test execution', 'Code search'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "mcp_gemini-api_gemini-api-docs_gemini_get_doc",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "chunk_id": {
        "description": "The exact ID of the chunk to retrieve, as returned by search_docs (e.g., 'guides/retries.md#backoff-strategy').",
        "type": "string"
      },
      "context": {
        "default": 0,
        "description": "Number of adjacent chunks to include before and after the target chunk. Default 0 (recommended). Chunks are self-contained; only increase after an initial read if you need broader page context.",
        "maximum": 5,
        "minimum": 0,
        "type": "integer"
      },
      "toolSummary": {
        "description": "Brief 2-5 word noun phrase describing the specific task. Capitalize like a sentence. Some examples: 'Directory analysis', 'Web search', 'Git status check', 'Test execution', 'Code search'.",
        "type": "string"
      }
    },
    "required": [
      "chunk_id",
      "toolSummary"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
