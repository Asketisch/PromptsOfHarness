---
tool: web_search
harness: qwen-code
source_path: packages/core/src/tools/web-search.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `web_search`

## 1. Description（模型可见描述）

Dynamically built via `getWebSearchToolDescription()`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | The search query (at least 2 characters). Be specific — single-keyword queries return weaker results. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          query: {
            description:
              'The search query (at least 2 characters). Be specific — single-keyword queries return weaker results.',
            type: 'string',
            minLength: 2,
          },
        },
        required: ['query'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Search`
