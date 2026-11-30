---
tool: edit
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/edit/edit.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/edit/edit.md
  - packages/agent-core-v2/src/agent/tools/edit/edit.ts
  - packages/agent-core-v2/src/agent/tools/edit/editTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `edit`

## 1. Description（模型可见描述）

Perform exact replacements in existing files.

- Drop the line-number prefix and tab; match only file content.
- `old_string` must be unique unless `replace_all` is set.
- If `old_string` is ambiguous, add surrounding context.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` |  |
| `old_string` | `string` | Yes | `-` |  |
| `new_string` | `string` | Yes | `-` |  |
| `replace_all` | `string` | No | `-` | Set true only when every occurrence of old_string should be replaced. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  path: z
    .string()
    .describe(
      'Path to the text file to edit. Relative paths resolve against the working directory; a path outside the working directory must be absolute.',
    ),
  old_string: z
    .string()
    .min(1)
    .describe(
      'Exact content to replace from the Read output view, without the line-number prefix. Use LF for pure CRLF files; use actual \\r escapes where Read shows \\r.',
    ),
  new_string: z
    .string()
    .describe(
      'Replacement text in the same Read output view. LF is written back as CRLF only for pure CRLF files.',
    ),
  replace_all: z
    .boolean()
    .optional()
    .describe('Set true only when every occurrence of old_string should be replaced.'),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
