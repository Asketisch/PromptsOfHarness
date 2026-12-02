---
tool: WebFetch
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.1.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - desktop-fable-5
---

# `WebFetch`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `WebFetchInput` / `WebFetchOutput`.

### cloud-fable-5.1

Fetches a URL, converts the page to markdown, and answers `prompt` against it using a small fast model.

- Fails on authenticated/private URLs — use an authenticated MCP tool or `gh` for those instead. claude.ai artifact links (claude.ai/artifact/{id} or claude.ai/code/artifact/{uuid}) are published artifacts: read them with the Artifact tool (action "read"), not WebFetch or curl.
- Fails on localhost and other hostnames without a dot; for a local server, use curl via Bash.
- HTTP is upgraded to HTTPS. Cross-host redirects are returned to you rather than followed; call again with the redirect URL.
- Responses are cached for 15 minutes per URL.

### desktop-fable-5

Fetches a URL, converts the page to markdown, and answers `prompt` against it using a small fast model.

- Fails on authenticated/private URLs — use an authenticated MCP tool or `gh` for those instead. Exception: claude.ai/code/artifact/{uuid} URLs ARE fetchable via your claude.ai login — use WebFetch, not curl (curl gets the SPA shell or a Cloudflare 403).
- HTTP is upgraded to HTTPS. Cross-host redirects are returned to you rather than followed; call again with the redirect URL.
- Responses are cached for 15 minutes per URL.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | The URL to fetch content from |
| `prompt` | `string` | Yes | `-` | The prompt to run on the fetched content |
| `offset` | `number` | No | `-` | Character position in the page text to start reading from. Use it to read on through a page too long for one call, with the value the previous result gave. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface WebFetchInput {
  /**
   * The URL to fetch content from
   */
  url: string;
  /**
   * The prompt to run on the fetched content
   */
  prompt: string;
  /**
   * Character position in the page text to start reading from. Use it to read on through a page too long for one call, with the value the previous result gave.
   */
  offset?: number;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `WebFetchOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `bytes` (`number`), `code` (`number`), `codeText` (`string`), `result` (`string`), `durationMs` (`number`), `url` (`string`), `artifactRead` (`{ slug: string; ver?: string; seeded?: false; }`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface WebFetchOutput {
  /**
   * Size of the fetched content in bytes
   */
  bytes: number;
  /**
   * HTTP response code
   */
  code: number;
  /**
   * HTTP response code text
   */
  codeText: string;
  /**
   * Processed result from applying the prompt to the content
   */
  result: string;
  /**
   * Time taken to fetch and process the content
   */
  durationMs: number;
  /**
   * The URL that was fetched
   */
  url: string;
  artifactRead?: {
    slug: string;
    ver?: string;
    seeded?: false;
  };
}
```

</details>
