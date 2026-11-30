---
tool: ListMcpResourcesTool
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.1.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - headless-fable-5.1
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `ListMcpResourcesTool`

## 1. Description（模型可见描述）

### cloud-fable-5.1

List available resources from configured MCP servers.
Each returned resource will include all standard MCP resource fields plus a 'server' field
indicating which server the resource belongs to.

Parameters:
- server (optional): The name of a specific MCP server to get resources from. If not provided,
  resources from all servers will be returned.

### desktop-fable-5

List available resources from configured MCP servers. Each returned resource will include all standard MCP resource fields plus a 'server' field indicating which server the resource belongs to.

Parameters:
- server (optional): The name of a specific MCP server to get resources from. If not provided,

  resources from all servers will be returned.

### fable-5.1

List available resources from configured MCP servers.  
Each returned resource will include all standard MCP resource fields plus a 'server' field
indicating which server the resource belongs to.

Parameters:
- server (optional): The name of a specific MCP server to get resources from. If not provided,
  resources from all servers will be returned.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `ListMcpResourcesInput` / `ListMcpResourcesOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server` | `string` | No | `-` | Optional server name to filter resources by |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "server": {
      "description": "Optional server name to filter resources by",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `ListMcpResourcesOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type ListMcpResourcesOutput = {
  /**
   * Resource URI
   */
  uri: string;
  /**
   * Resource name
   */
  name: string;
  /**
   * MIME type of the resource
   */
  mimeType?: string;
  /**
   * Resource description
   */
  description?: string;
  /**
   * Server that provides this resource
   */
  server: string;
}[];
```

</details>
