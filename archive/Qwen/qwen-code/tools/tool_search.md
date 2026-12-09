---
tool: tool_search
harness: qwen-code
source_path: packages/core/src/tools/tool-search.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `tool_search`

## 1. Description（模型可见描述）

Review deferred tool declarations by exact name (select:A,B), keywords, or +required plus keywords (require the term in the name). max_results caps results. The <functions> block lists names, descriptions, and parameter schemas. After review, invoke hidden tools via tool_call with the exact name and schema-shaped arguments. Call declared tools directly. Search leaves the active tool list unchanged. A tool-set refresh may re-declare tools called directly in live history.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | Query to find deferred tools. Use "select:<tool_name>" for direct selection, or keywords to search. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          query: {
            type: 'string',
            description:
              'Query to find deferred tools. Use "select:<tool_name>" for direct selection, or keywords to search.',
            // Reject empty queries at validation time so the model
            // doesn't waste a tool call to discover the runtime error
            // (`Error: query is empty`). The runtime guard stays as a
            // safety net for whitespace-only inputs that pass minLength.
            minLength: 1,
          },
          max_results: {
            type: 'integer',
            description: 'Maximum number of results to return (default: 5)',
            minimum: 1,
            maximum: HARD_MAX_RESULTS,
            default: DEFAULT_MAX_RESULTS,
          },
        },
        required: ['query'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
