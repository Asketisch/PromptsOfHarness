---
tool: tool_search
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/search/description.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/search/description.ts
  - apps/zcode-cli/packages/contracts/src/tools/tool-search.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `tool_search`

## 1. Description（模型可见描述）

Fetches full schema definitions for deferred tools so they can be called.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` |  |
| `max_results` | `string` | No | `TOOL_SEARCH_DEFAULT_RESULTS` | Maximum number of results to return (default: 5) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  query: z
    .string()
    .describe(
      'Query to find deferred tools. Use "select:<tool_name>" for direct selection, or keywords to search. Regular expressions are not supported.',
    ),
  max_results: z
    .number()
    .optional()
    .default(TOOL_SEARCH_DEFAULT_RESULTS)
    .describe("Maximum number of results to return (default: 5)"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const ToolSearchOutputSchema = z.object({
  matches: z.array(z.string()),
  query: z.string(),
  total_deferred_tools: z.number(),
  pending_mcp_servers: z.array(z.string()).optional(),
  failed_mcp_servers: z.array(ToolSearchMcpFailureSchema).optional(),
});
```

</details>
