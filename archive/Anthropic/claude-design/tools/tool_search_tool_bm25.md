---
tool: tool_search_tool_bm25
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `tool_search_tool_bm25`

## 1. Description（模型可见描述）

Searches for functions using BM25 ranking

```json
{
  "name": "tool_search_tool_bm25",
  "parameters": {
    "description": "Input schema for tool_search_bm25 tool.",
    "properties": {
      "limit": {
        "description": "Maximum number of matching tools to return (default: 5)",
        "maximum": 10000,
        "minimum": 1,
        "type": "integer"
      },
      "query": {
        "description": "Natural language search query to find relevant tools using BM25 scoring algorithm. Supports multi-word queries with automatic tokenization, stemming, and stopword removal. Tools are ranked by relevance based on term frequency and inverse document frequency. Maximum 500 characters.",
        "maxLength": 500,
        "type": "string"
      }
    },
    "required": [
      "query"
    ],
    "type": "object"
  }
}
```


Some tools are deferred and not listed above (the local_* and fig_* families above surface only once the user attaches a local folder or a .fig; MCP connectors such as Slack or Google Drive surface via tool_search_tool_bm25). When a deferred tool is surfaced later in the conversation, its full schema appears as a `<function>{...}</function>` definition inside a `<functions>` block (the same encoding as the tool list above), and it is immediately callable exactly like any tool defined here.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `integer` | No | `-` | Maximum number of matching tools to return (default: 5) |
| `query` | `string` | Yes | `-` | Natural language search query to find relevant tools using BM25 scoring algorithm. Supports multi-word queries with automatic tokenization, stemming, and stopword removal. Tools are ranked by relevance based on term frequency and inverse document frequency. Maximum 500 characters. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "tool_search_tool_bm25",
  "parameters": {
    "description": "Input schema for tool_search_bm25 tool.",
    "properties": {
      "limit": {
        "description": "Maximum number of matching tools to return (default: 5)",
        "maximum": 10000,
        "minimum": 1,
        "type": "integer"
      },
      "query": {
        "description": "Natural language search query to find relevant tools using BM25 scoring algorithm. Supports multi-word queries with automatic tokenization, stemming, and stopword removal. Tools are ranked by relevance based on term frequency and inverse document frequency. Maximum 500 characters.",
        "maxLength": 500,
        "type": "string"
      }
    },
    "required": [
      "query"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
