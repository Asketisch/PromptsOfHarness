---
tool: read_mcp_resource
harness: qwen-code
source_path: packages/core/src/tools/read-mcp-resource.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `read_mcp_resource`

## 1. Description（模型可见描述）

Reads a resource from a configured MCP server by server_name and URI. ' +
        'The server_name must match a configured MCP server (see the session ' +
        'MCP server list or /mcp). The uri must be an exact resource URI ' +
        'previously advertised by that server. Use this tool when the user ' +
        'asks you to read a specific MCP resource; for inline prompt ' +
        'references, prefer the @server:uri syntax.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server_name` | `string` | Yes | `-` | The configured MCP server name. |
| `uri` | `string` | Yes | `-` | The exact resource URI to read from that server. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          server_name: {
            type: 'string',
            minLength: 1,
            // Bound like `uri`: server_name is also reflected verbatim into the
            // frame delimiters, which sit outside the content-size cap.
            maxLength: 1024,
            description: 'The configured MCP server name.',
          },
          uri: {
            type: 'string',
            minLength: 1,
            // Bound model-supplied URIs: they're reflected verbatim into the
            // resource frame delimiters, which sit outside the content-size cap.
            maxLength: 4096,
            description: 'The exact resource URI to read from that server.',
          },
        },
        required: ['server_name', 'uri'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `// Remote read with no side effects — same class as web_fetch. Using
      // Kind.Fetch (vs Kind.Other) also keeps it in CONCURRENCY_SAFE_KINDS so
      // multiple resource reads can run in parallel.
      Kind.Fetch`
