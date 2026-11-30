---
tool: mcp
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `mcp`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `McpInput` / `McpOutput`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface McpInput {
  [k: string]: unknown;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `McpOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type McpOutput =
  | string
  | {
      type: string;
      [k: string]: unknown;
    }[]
  | {
      [k: string]: unknown;
    };
```

</details>
