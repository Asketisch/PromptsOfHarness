---
tool: write
harness: mimo-code
source_path: packages/cli/src/tool/write.ts
evidence_paths:
  - packages/cli/src/tool/write.ts
  - packages/cli/src/tool/write.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `write`

## 1. Description（模型可见描述）

Writes a file to the local filesystem.

Usage:
- The `file_path` parameter identifies the file to write.
- This tool will overwrite the existing file if there is one at the provided path.
- If this is an existing file, prefer using the Read tool first so you overwrite intentional content rather than a stale guess.
- ALWAYS prefer editing existing files in the codebase. NEVER write new files unless explicitly required.
- NEVER proactively create documentation files (*.md) or README files. Only create documentation files if explicitly requested by the User.
- Only use emojis if the user explicitly requests it. Avoid writing emojis to files unless asked.
- For large files, prefer writing the content in multiple smaller steps rather than one big call: a single very large write may exceed the output limit and get truncated, leaving the file incomplete or corrupted. Write an initial portion with this tool, then add the remaining sections with follow-up Edit tool calls.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `content` | `string` | Yes | `-` | The content to write to the file |
| `file_path` | `string` | Yes | `-` | Path to the file to write |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
        content: z.string().describe("The content to write to the file"),
        file_path: z.string().describe("Path to the file to write"),
      })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
