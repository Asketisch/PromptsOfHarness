---
tool: edit
harness: minimax-code
source_path: third_party/pi-mono/packages/coding-agent/src/core/tools/edit.ts
schema_origin: typebox
output_contract: llm-content-and-display
---

# `edit`

## 1. Description（模型可见描述）

Edit a single file using exact text replacement. Every edits[].oldText must match a unique, non-overlapping region of the original file. If two changes affect the same block or nearby lines, merge them into one edit instead of emitting overlapping edits. Do not include large unchanged regions just to connect distant changes.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `oldText` | `string` | Yes | `-` | Exact text for one targeted replacement. It must be unique in the original file and must not overlap with any other edits[].oldText in the same call. |
| `newText` | `string` | Yes | `-` | Replacement text for this targeted edit. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
Type.Object({
		oldText: Type.String({
			description:
				"Exact text for one targeted replacement. It must be unique in the original file and must not overlap with any other edits[].oldText in the same call.",
		}),
		newText: Type.String({ description: "Replacement text for this targeted edit." }),
	})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Pi-mono `AgentToolResult`: returns `{ content: (TextContent | ImageContent)[], details }` (LLM receives `content`, UI reads `details`).

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface EditToolDetails {
	/** Display-oriented diff of the changes made (a one-line notice when `diffOmitted` is set) */
	diff: string;
	/** Standard unified patch of the changes made; absent exactly when `patchOmitted` is set */
	patch?: string;
	/** Line number of the first change in the new file (for editor navigation) */
	firstChangedLine?: number;
	/** Set when the diff exceeded DIFF_MAX_EDIT_LENGTH / DIFF_TIMEOUT_MS. The file was still written. */
	diffOmitted?: DiffOmittedReason;
	/** Why `patch` is absent. Mirrors `diffOmitted`, and also covers the patch timing out on its own. */
	patchOmitted?: DiffOmittedReason;
}
```

</details>
