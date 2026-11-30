---
tool: write
harness: minimax-code
source_path: third_party/pi-mono/packages/coding-agent/src/core/tools/write.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `write`

## 1. Description（模型可见描述）

Write content to a file. Creates the file if it doesn't exist, overwrites if it does. Automatically creates parent directories.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Path to the file to write (relative or absolute) |
| `content` | `string` | Yes | `-` | Content to write to the file |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	path: Type.String({ description: "Path to the file to write (relative or absolute)" }),
	content: Type.String({ description: "Content to write to the file" }),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).
