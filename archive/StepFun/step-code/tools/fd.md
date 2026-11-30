---
tool: fd
harness: step-code
source_path: packages/coding-agent/src/core/tools/find.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `fd`

## 1. Description（模型可见描述）

Search for files by glob pattern. Returns matching file paths relative to the search directory. Respects .gitignore when fd or git ls-files is available. Output is truncated to ${DEFAULT_LIMIT} results or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | Glob pattern to match files, e.g. '*.ts', '**/*.json', or 'src/**/*.spec.ts' |
| `path` | `string` | No | `current directory)"` | Directory to search in (default: current directory) |
| `limit` | `number` | No | `1000)"` | Maximum number of results (default: 1000) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	pattern: Type.String({
		description: "Glob pattern to match files, e.g. '*.ts', '**/*.json', or 'src/**/*.spec.ts'",
	}),
	path: Type.Optional(Type.String({ description: "Directory to search in (default: current directory)" })),
	limit: Type.Optional(Type.Number({ description: "Maximum number of results (default: 1000)" })),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface FindToolDetails {
	truncation?: TruncationResult;
	resultLimitReached?: number;
	backend?: FindBackendName;
	/**
	 * Resolved match list, exactly as rendered, with no notices attached.
	 * Consumers that need paths should read this rather than parsing the
	 * rendered text: a valid path may itself start with `[` or `WARNING:`,
	 * which are the same prefixes used by the appended notice block.
	 * `undefined` means the backend did not report paths (custom operations);
	 * an empty array means the search genuinely matched nothing.
	 */
	files?: string[];
}
```

</details>
