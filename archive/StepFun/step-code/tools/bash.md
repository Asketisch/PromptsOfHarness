---
tool: bash
harness: step-code
source_path: packages/coding-agent/src/core/tools/bash.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `bash`

## 1. Description（模型可见描述）

Shell command to execute

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | Shell command to execute |
| `timeout` | `number` | No | `-` | Timeout in seconds (optional, no default timeout) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	command: Type.String({ description: "Shell command to execute" }),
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
	/** Producer-generated display suffix, retained without parsing rendered status text. */
	outputFooter?: CommandOutputFooter;
	/** Observed command outcome, independent of whether the tool invocation failed. */
	execution?: BashExecutionOutcome;
	/** Whether the Step character cap shortened the inline output. */
	stepTruncated?: boolean;
}
```

</details>
