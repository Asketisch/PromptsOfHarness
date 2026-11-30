---
tool: mcp_gemini-api_gemini-api-docs_gemini_search_docs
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

# `mcp_gemini-api_gemini-api-docs_gemini_search_docs`

## 1. Description（模型可见描述）

This is a tool from the gemini-api_gemini-api-docs MCP server.  
Search current upstream Google Gemini API and SDK documentation. For implementation questions, first filter by language and use scope sdk; use scope type-reference only when exact symbol or type details are needed. Prefer SDK root documentation, official examples, and upstream source. SDK results can include generated compatibility evidence: never reproduce a form labelled Previous SDK—do not use, even as an alternative; use only forms labelled Current SDK. When generating an implementation answer, return one current-SDK solution and do not add previous-SDK alternatives. Use scope migration or deprecated only when that material is explicitly requested. Use exact identifiers and method names.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `api` | `string (`generate-content`, `interactions`)` | No | `-` | Generation API: interactions (modern API) or generate-content (classic API). |
| `cursor` | `string` | No | `-` | Opaque pagination token returned from a previous search. Omit for the first page. |
| `language` | `string (`dotnet`, `go`, `java`, `javascript`, `python`)` | No | `-` | Filter results by language. |
| `limit` | `integer` | No | `10` | Maximum number of results to return. Default is 10. |
| `query` | `string` | Yes | `-` | The search query — use method names, class names, error types, or describe what you want to do (e.g., 'links.create', 'RateLimitError', 'how to paginate'). |
| `scope` | `string (`api-reference`, `deprecated`, `guide`, `migration`, `sdk`, `type-reference`)` | No | `-` | Filter results by scope. |
| `source` | `string (`dotnet-sdk`, `gemini-api-guides`, `gemini-api-reference`, `gemini-api-schema`, `go-sdk`, `java-sdk`, `javascript-sdk`, `python-sdk`)` | No | `-` | Filter results by source. |
| `toolSummary` | `string` | Yes | `-` | Brief 2-5 word noun phrase describing the specific task. Capitalize like a sentence. Some examples: 'Directory analysis', 'Web search', 'Git status check', 'Test execution', 'Code search'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "mcp_gemini-api_gemini-api-docs_gemini_search_docs",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "api": {
        "description": "Generation API: interactions (modern API) or generate-content (classic API).",
        "enum": [
          "generate-content",
          "interactions"
        ],
        "type": "string"
      },
      "cursor": {
        "description": "Opaque pagination token returned from a previous search. Omit for the first page.",
        "type": "string"
      },
      "language": {
        "description": "Filter results by language.",
        "enum": [
          "dotnet",
          "go",
          "java",
          "javascript",
          "python"
        ],
        "type": "string"
      },
      "limit": {
        "default": 10,
        "description": "Maximum number of results to return. Default is 10.",
        "maximum": 50,
        "minimum": 1,
        "type": "integer"
      },
      "query": {
        "description": "The search query — use method names, class names, error types, or describe what you want to do (e.g., 'links.create', 'RateLimitError', 'how to paginate').",
        "type": "string"
      },
      "scope": {
        "description": "Filter results by scope.",
        "enum": [
          "api-reference",
          "deprecated",
          "guide",
          "migration",
          "sdk",
          "type-reference"
        ],
        "type": "string"
      },
      "source": {
        "description": "Filter results by source.",
        "enum": [
          "dotnet-sdk",
          "gemini-api-guides",
          "gemini-api-reference",
          "gemini-api-schema",
          "go-sdk",
          "java-sdk",
          "javascript-sdk",
          "python-sdk"
        ],
        "type": "string"
      },
      "toolSummary": {
        "description": "Brief 2-5 word noun phrase describing the specific task. Capitalize like a sentence. Some examples: 'Directory analysis', 'Web search', 'Git status check', 'Test execution', 'Code search'.",
        "type": "string"
      }
    },
    "required": [
      "query",
      "toolSummary"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
