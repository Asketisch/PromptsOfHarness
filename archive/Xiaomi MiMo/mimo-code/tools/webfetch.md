---
tool: webfetch
harness: mimo-code
source_path: packages/cli/src/tool/webfetch.ts
evidence_paths:
  - packages/cli/src/tool/webfetch.ts
  - packages/cli/src/tool/webfetch.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `webfetch`

## 1. Description（模型可见描述）

- Fetches content from a specified URL
- Takes a URL and optional format as input
- Fetches the URL content, converts to requested format (markdown by default)
- Returns the content in the specified format
- Use this tool when you need to retrieve and analyze web content

Usage notes:
  - IMPORTANT: if another tool is present that offers better web fetching capabilities, is more targeted to the task, or has fewer restrictions, prefer using that tool instead of this one.
  - The URL must be a fully-formed valid URL
  - HTTP URLs will be automatically upgraded to HTTPS
  - Format options: "markdown" (default), "text", or "html"
  - This tool is read-only and does not modify any files
  - Results may be summarized if the content is very large

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | The URL to fetch content from |
| `format` | `string` | No | `"markdown"` | The format to return the content in (text, markdown, or html). Defaults to markdown. |
| `timeout` | `number` | No | `-` | Optional timeout in seconds (max 120) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  url: z.string().describe("The URL to fetch content from"),
  format: z
    .enum(["text", "markdown", "html"])
    .default("markdown")
    .describe("The format to return the content in (text, markdown, or html). Defaults to markdown."),
  timeout: z.number().describe("Optional timeout in seconds (max 120)").optional(),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
