---
tool: ClaudeDesign
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `ClaudeDesign`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `ClaudeDesignInput` / `ClaudeDesignOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `string` | Yes | `-` | Claude Design action to perform. Call with "list" first to discover the available operations and their argument schemas. |
| `arguments` | `{ [k: string]: unknown; }` | Yes | `-` | Action input object (server-validated). Pass {} for operations that take no input. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface ClaudeDesignInput {
  /**
   * Claude Design action to perform. Call with "list" first to discover the available operations and their argument schemas.
   */
  operation: string;
  /**
   * Action input object (server-validated). Pass {} for operations that take no input.
   */
  arguments: {
    [k: string]: unknown;
  };
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `ClaudeDesignOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `operation` (`string`), `content` (`{ [k: string]: unknown; }[]`), `isError` (`boolean`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ClaudeDesignOutput {
  operation: string;
  content: {
    [k: string]: unknown;
  }[];
  isError?: boolean;
}
```

</details>
