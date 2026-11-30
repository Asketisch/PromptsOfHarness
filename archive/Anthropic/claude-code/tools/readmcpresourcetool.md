---
tool: ReadMcpResourceTool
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

# `ReadMcpResourceTool`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Reads a specific resource from an MCP server, identified by server name and resource URI.

Parameters:
- server (required): The name of the MCP server from which to read the resource
- uri (required): The URI of the resource to read

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `ReadMcpResourceInput` / `ReadMcpResourceOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server` | `string` | Yes | `-` | The MCP server name |
| `uri` | `string` | Yes | `-` | The resource URI to read |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "server": {
      "description": "The MCP server name",
      "type": "string"
    },
    "uri": {
      "description": "The resource URI to read",
      "type": "string"
    }
  },
  "required": [
    "server",
    "uri"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `ReadMcpResourceOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `contents` (`{ /** * Resource URI */ uri: string; /** * MIME type of the content */ mimeType?: strin...`), `error` (`string`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ReadMcpResourceOutput {
  contents: {
    /**
     * Resource URI
     */
    uri: string;
    /**
     * MIME type of the content
     */
    mimeType?: string;
    /**
     * Text content of the resource
     */
    text?: string;
    /**
     * Path where binary blob content was saved
     */
    blobSavedTo?: string;
  }[];
  /**
   * Human-readable error when the server could not read the resource
   */
  error?: string;
}
```

</details>
