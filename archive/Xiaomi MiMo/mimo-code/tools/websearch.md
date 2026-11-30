---
tool: websearch
harness: mimo-code
source_path: packages/cli/src/tool/websearch/index.ts
evidence_paths:
  - packages/cli/src/tool/websearch/index.ts
  - packages/cli/src/tool/websearch/websearch.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `websearch`

## 1. Description（模型可见描述）

- Search the web - performs real-time web searches and can scrape content from specific URLs
- Provides up-to-date information for current events and recent data
- Supports configurable result counts and returns the content from the most relevant websites
- Use this tool for accessing information beyond knowledge cutoff
- Searches are performed automatically within a single API call

Usage notes:
  - Supports live crawling modes: 'fallback' (backup if cached unavailable) or 'preferred' (prioritize live crawling)
  - Search types: 'auto' (balanced), 'fast' (quick results), 'deep' (comprehensive search)
  - Configurable context length for optimal LLM integration
  - Domain filtering and advanced search options available

The current year is {{year}}. You MUST use this year when searching for recent information or current events
- Example: If the current year is 2026 and the user asks for "latest AI news", search for "AI news 2026", NOT "AI news 2025"

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | Websearch query |
| `numResults` | `number` | No | `-` | Number of search results to return (default: 8) |
| `timeout` | `number` | No | `-` | Optional timeout in seconds (max 120) |
| `livecrawl` | `string` | No | `-` |  |
| `type` | `string` | No | `-` | Search type - 'auto': balanced search (default), 'fast': quick results, 'deep': comprehensive search |
| `contextMaxCharacters` | `string` | No | `-` | Maximum characters for context string optimized for LLMs (default: 10000) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  query: z.string().describe("Websearch query"),
  numResults: z.number().optional().describe("Number of search results to return (default: 8)"),
  timeout: z.number().describe("Optional timeout in seconds (max 120)").optional(),
  livecrawl: z
    .enum(["fallback", "preferred"])
    .optional()
    .describe(
      "Live crawl mode - 'fallback': use live crawling as backup if cached content unavailable, 'preferred': prioritize live crawling (default: 'fallback')",
    ),
  type: z
    .enum(["auto", "fast", "deep"])
    .optional()
    .describe("Search type - 'auto': balanced search (default), 'fast': quick results, 'deep': comprehensive search"),
  contextMaxCharacters: z
    .number()
    .optional()
    .describe("Maximum characters for context string optimized for LLMs (default: 10000)"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
