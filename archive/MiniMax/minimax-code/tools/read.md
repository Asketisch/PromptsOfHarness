---
tool: read
harness: minimax-code
source_path: third_party/pi-mono/packages/coding-agent/src/core/tools/read.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `read`

## 1. Description（模型可见描述）

Read the contents of a file. Supports text files and images (jpg, png, gif, webp). Images are sent as attachments. For text files, output is truncated to ${DEFAULT_MAX_LINES} lines or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first). Use offset/limit for large files. When you need the full file, continue with offset until complete.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Path to the file to read (relative or absolute) |
| `offset` | `number` | No | `-` | Line number to start reading from (1-indexed) |
| `limit` | `number` | No | `-` | Maximum number of lines to read |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	path: Type.String({ description: "Path to the file to read (relative or absolute)" }),
	offset: Type.Optional(Type.Number({ description: "Line number to start reading from (1-indexed)" })),
	limit: Type.Optional(Type.Number({ description: "Maximum number of lines to read" })),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ReadToolDetails {
	truncation?: TruncationResult;
	/** Undecorated text-file facts retained before continuation notices are added. */
	textFile?: ReadTextFileResult;
}
```

</details>
