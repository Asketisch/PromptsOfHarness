---
tool: WebFetch
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `WebFetch`

## 1. Description（模型可见描述）

**Description:**

Fetch content from a specified URL and return its contents in a readable markdown format. Use this tool when you need to retrieve and analyze webpage content.

- The URL must be a fully-formed, valid URL.
- This tool is read-only and will not work for requests intended to have side effects.
- This fetch tries to return live results but may return previously cached content.
- Authentication is not supported, and an error will be returned if the URL requires authentication.
- If the URL is returning a non-200 status code, e.g. 404, the tool will not return the content and will instead return an error message.
- This fetch runs from an isolated server. Hosts like localhost or private IPs will not work.
- This tool does not support fetching binary content, e.g. media or PDFs.
- For static assets and non-webpage URLs, use the `Shell` tool instead.


Some sites' firewalls block this tool's fetch provider with a 403 or a block page (e.g. "Request Rejected"). That is not evidence the page does not exist: fall back to a browser subagent when one is available, or `curl` via Shell (your box egresses from a different network).

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | The URL to fetch. The content will be converted to a readable markdown format. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "url": {
      "description": "The URL to fetch. The content will be converted to a readable markdown format.",
      "type": "string"
    }
  },
  "required": [
    "url"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
