---
tool: google_web_search
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `google_web_search`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (google_web_search)

Performs a web search using Google Search (via the Gemini API) and returns the results. This tool is useful for finding information on the internet based on a query.

### Model: `gemini-3-pro-preview` (google_web_search)

Performs a grounded Google Search to find information across the internet. Returns a synthesized answer with citations (e.g., [1]) and source URIs. Best for finding up-to-date documentation, troubleshooting obscure errors, or broad research. Use this when you don't have a specific URL. If a search result requires deeper analysis, follow up by using 'web_fetch' on the provided URI.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | The search query to find information on the web. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "query": {
      "description": "The search query to find information on the web.",
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `google_web_search` captured under model `gemini-2.5-pro`.

- Snapshot variant `google_web_search` captured under model `gemini-3-pro-preview`.
