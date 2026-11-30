---
tool: web_fetch
harness: qwen-code
source_path: packages/core/src/tools/web-fetch.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `web_fetch`

## 1. Description（模型可见描述）

Fetches content from a specified URL and processes it using an AI model
- Takes a URL and a prompt as input
- Supports content negotiation for markdown (reduces tokens by ~80%)
- Fetches the URL content and converts HTML to markdown (links preserved)
- Processes the content with the prompt using an AI model
- Returns the model's response about the content, prefixed with fetch metadata (HTTP status, content type, size)
- Use this tool when you need to retrieve and analyze web content

Usage notes:
  - IMPORTANT: This tool cannot access authenticated or private URLs (e.g. Google Docs, Confluence, Jira, private GitHub). If an MCP-provided web fetch tool is available, prefer using that tool instead of this one, as it may have fewer restrictions. All MCP-provided tools start with "mcp__".
  - The URL must be a fully-formed valid URL
  - Plain-http URLs to public hosts are upgraded to https automatically; localhost/private hosts are fetched as-is
  - When a URL redirects to a different host, the redirect is NOT followed; the tool returns the redirect URL so you can re-issue web_fetch with it
  - Binary content (PDFs, images, archives) is saved to a local file; the result includes the file path — use read_file on it (it reads PDFs and images natively)
  - Repeated fetches of the same URL within 15 minutes are served from a local cache
  - The prompt should describe what information you want to extract from the page
  - format parameter (optional): controls only the Accept header sent to the server. All content is normalized to plain text for LLM processing, regardless of format.
  - "auto" (default): Prefers markdown via content negotiation, accepts HTML, text, or other content as fallback. Use when user does NOT specify a format.
  - "markdown": Prefers text/markdown. Use when user explicitly asks for markdown content.
  - "html": Prefers text/html. Content is still converted to markdown for LLM processing.
  - "text": Prefers text/plain. Use when user explicitly asks for plain text.
  - This tool does not modify any files (other than saving fetched binary content)
  - Results may be summarized if the content is very large
  - Supports both public and private/localhost URLs using direct fetch

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | The URL to fetch content from |
| `prompt` | `string` | Yes | `-` | The prompt to run on the fetched content |
| `format` | `string` | No | `-` | Preferred content format (Accept header only): auto (default, prefers markdown), markdown, html, or text. All content is normalized to plain text. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          url: {
            description: 'The URL to fetch content from',
            type: 'string',
          },
          prompt: {
            description: 'The prompt to run on the fetched content',
            type: 'string',
          },
          format: {
            description:
              'Preferred content format (Accept header only): auto (default, prefers markdown), markdown, html, or text. All content is normalized to plain text.',
            type: 'string',
            enum: ['auto', 'markdown', 'html', 'text'],
          },
        },
        required: ['url', 'prompt'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Fetch`
