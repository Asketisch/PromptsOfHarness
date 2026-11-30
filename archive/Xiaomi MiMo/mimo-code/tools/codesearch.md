---
tool: codesearch
harness: mimo-code
source_path: packages/cli/src/tool/codesearch.ts
evidence_paths:
  - packages/cli/src/tool/codesearch.ts
  - packages/cli/src/tool/codesearch.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `codesearch`

## 1. Description（模型可见描述）

- Search and get relevant context for any programming task using Exa Code API
- Provides the highest quality and freshest context for libraries, SDKs, and APIs
- Use this tool for ANY question or task related to programming
- Returns comprehensive code examples, documentation, and API references
- Optimized for finding specific programming patterns and solutions

Usage notes:
  - Adjustable token count (1000-50000) for focused or comprehensive results
  - Default 5000 tokens provides balanced context for most queries
  - Use lower values for specific questions, higher values for comprehensive documentation
  - Supports queries about frameworks, libraries, APIs, and programming concepts
  - Examples: 'React useState hook examples', 'Python pandas dataframe filtering', 'Express.js middleware'

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` |  |
| `tokensNum` | `string` | No | `5000` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
        query: z
          .string()
          .describe(
            "Search query to find relevant context for APIs, Libraries, and SDKs. For example, 'React useState hook examples', 'Python pandas dataframe filtering', 'Express.js middleware', 'Next js partial prerendering configuration'",
          ),
        tokensNum: z
          .number()
          .min(1000)
          .max(50000)
          .default(5000)
          .describe(
            "Number of tokens to return (1000-50000). Default is 5000 tokens. Adjust this value based on how much context you need - use lower values for focused queries and higher values for comprehensive documentation.",
          ),
      })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
