---
tool: custom
harness: step-code
source_path: packages/coding-agent/src/core/tools/grep.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `custom`

## 1. Description（模型可见描述）

Search file contents for a pattern. Returns matching lines with file paths and line numbers. Respects .gitignore when ripgrep or git grep is available. Output is truncated to ${DEFAULT_LIMIT} matches or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first). Long lines are truncated to ${GREP_MAX_LINE_LENGTH} chars.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | Search pattern (regex or literal string) |
| `path` | `string` | No | `current directory)"` | Directory or file to search (default: current directory) |
| `glob` | `string` | No | `-` | Filter files by glob pattern, e.g. '*.ts' or '**/*.spec.ts' |
| `ignoreCase` | `boolean` | No | `false)"` | Case-insensitive search (default: false) |
| `literal` | `boolean` | No | `false)"` | Treat pattern as literal string instead of regex (default: false) |
| `context` | `number` | No | `0)"` | Number of lines to show before and after each match (default: 0) |
| `limit` | `number` | No | `100)"` | Maximum number of matches to return (default: 100) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	pattern: Type.String({ description: "Search pattern (regex or literal string)" }),
	path: Type.Optional(Type.String({ description: "Directory or file to search (default: current directory)" })),
	glob: Type.Optional(Type.String({ description: "Filter files by glob pattern, e.g. '*.ts' or '**/*.spec.ts'" })),
	ignoreCase: Type.Optional(Type.Boolean({ description: "Case-insensitive search (default: false)" })),
	literal: Type.Optional(
		Type.Boolean({ description: "Treat pattern as literal string instead of regex (default: false)" }),
	),
	context: Type.Optional(
		Type.Number({ description: "Number of lines to show before and after each match (default: 0)" }),
	),
	limit: Type.Optional(Type.Number({ description: "Maximum number of matches to return (default: 100)" })),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface GrepToolDetails {
	truncation?: TruncationResult;
	matchLimitReached?: number;
	linesTruncated?: boolean;
	backend?: SearchBackendName;
	/**
	 * Structured match rows, for consumers that need the exact file/line rather
	 * than the rendered text. The backends already know these values; without
	 * this they were flattened into `path:line: text` and had to be parsed back
	 * out, which silently mis-reads any row whose path or text itself contains a
	 * `:<digits>:` shape. Never sent to the LLM (details are local metadata).
	 */
	matchRows?: GrepMatchRow[];
}
```

</details>
