---
tool: bash
harness: minimax-code
source_path: third_party/pi-mono/packages/coding-agent/src/core/tools/bash.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `bash`

## 1. Description（模型可见描述）

Command to execute in the current shell. On Windows the default shell is PowerShell; use PowerShell syntax unless the configured shell is bash.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | Command to execute in the current shell. On Windows the default shell is PowerShell; use PowerShell syntax unless the configured shell is bash. |
| `timeout` | `number` | No | `-` | Timeout in seconds (optional, no default timeout) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	command: Type.String({
		description:
			"Command to execute in the current shell. On Windows the default shell is PowerShell; use PowerShell syntax unless the configured shell is bash.",
	}),
	timeout: Type.Optional(Type.Number({ description: "Timeout in seconds (optional, no default timeout)" })),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface BashToolDetails {
	truncation?: TruncationResult;
	fullOutputPath?: string;
	execution?: BashExecutionOutcome;
	timing?: { commandTimerStartedAt: number; commandDeadlineAt: number };
	output?: {
		rawBytes: number;
		persistence: "inline" | "complete" | "incomplete" | "host";
		persistenceError?: string;
		partialOutputPath?: string;
	};
	/** Exact process facts retained for consumers that need split streams. */
	processOutput?: BashProcessOutput;
}
```

</details>
