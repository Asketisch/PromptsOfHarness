---
tool: WebFetch
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `WebFetch`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `WebFetchInput` / `WebFetchOutput`.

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
