---
tool: web-search
harness: kimi-code
source_path: packages/agent-core-v2/src/features/web/tools/web-search/web-search.md
evidence_paths:
  - packages/agent-core-v2/src/features/web/tools/web-search/web-search.md
  - packages/agent-core-v2/src/features/web/tools/web-search/web-search.ts
  - packages/agent-core-v2/src/features/web/tools/web-search/webSearchTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `web-search`

## 1. Description（模型可见描述）

Search the web for information. Use this when you need up-to-date information from the internet.

Each result includes its title, its URL, and a snippet, plus its source site and publication date when available. Results are short summaries, not full pages — when a result looks relevant, call the FetchURL tool on its URL to read the full page content. Fetch only the few URLs you actually need. Prefer specific queries, and refine the query if the results don't contain what you need.

When you rely on a result in your answer, cite its source URL so the user can verify it.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | The query text to search for. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  query: z.string().describe('The query text to search for.'),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
