---
tool: RefreshMcpTools
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `RefreshMcpTools`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `RefreshMcpToolsInput` / `RefreshMcpToolsOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server` | `string` | No | `-` | Optional server name: refresh only this server. Omit to refresh all connected servers. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface RefreshMcpToolsInput {
  /**
   * Optional server name: refresh only this server. Omit to refresh all connected servers.
   */
  server?: string;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `RefreshMcpToolsOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type RefreshMcpToolsOutput = {
  /**
   * Server name
   */
  server: string;
  /**
   * refreshed: tool list re-queried and applied. error: the re-query failed and the previous tool set was kept. not_connected: the server has no live connection to query (this tool never dials).
   */
  status: "refreshed" | "error" | "not_connected";
  /**
   * Number of tools now available from this server
   */
  toolCount?: number;
  /**
   * Tool names this refresh added
   */
  added?: string[];
  /**
   * Tool names this refresh removed
   */
  removed?: string[];
  /**
   * Why the refresh failed or the server was unavailable
   */
  error?: string;
}[];
/**
 * MCP tool execution result
 */
```

</details>
