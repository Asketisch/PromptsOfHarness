---
tool: ls
harness: minimax-code
source_path: third_party/pi-mono/packages/coding-agent/src/core/tools/ls.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `ls`

## 1. Description（模型可见描述）

List directory contents. Returns entries sorted alphabetically, with '/' suffix for directories. Includes dotfiles. Output is truncated to ${DEFAULT_LIMIT} entries or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | No | `current directory)"` | Directory to list (default: current directory) |
| `limit` | `number` | No | `500)"` | Maximum number of entries to return (default: 500) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	path: Type.Optional(Type.String({ description: "Directory to list (default: current directory)" })),
	limit: Type.Optional(Type.Number({ description: "Maximum number of entries to return (default: 500)" })),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface LsToolDetails {
	truncation?: TruncationResult;
	entryLimitReached?: number;
}
```

</details>
