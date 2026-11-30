---
tool: search_web
harness: step-code
source_path: packages/coding-agent/src/step/search-web-tool.ts
evidence_paths:
  - packages/coding-agent/src/step/search-web-tool.ts
  - packages/coding-agent/src/step/system-prompt.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `search_web`

## 1. Description（模型可见描述）

Search query text

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | Search query text |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
	query: Type.String({ description: "Search query text" }),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface SearchWebDetails {
	query: string;
	resultCount: number;
	urls: string[];
	/** Backend that produced this answer. */
	provider?: string;
	/** True when the answer came from a free provider instead of the paid tier. */
	degraded?: boolean;
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- **Step Appendix Rule (`TOOL_RULES[search_web]`)**: Use search_web for current or external information; when it informs the answer, cite relevant URLs in a final Sources: section.
