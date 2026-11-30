---
tool: write
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/os/write/write.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/os/write/write.md
  - packages/agent-core-v2/src/agent/tools/os/write/write.ts
  - packages/agent-core-v2/src/agent/tools/os/write/writeTool.ts
schema_origin: markdown-and-zod
output_contract: structured-and-rendered
---

# `write`

## 1. Description（模型可见描述）

Create, append to, or replace a file entirely.

- Use Write only for new files, complete replacements, or content with little continuity.
- Do not create unsolicited documentation files (`*.md` write-ups, `README`s, summaries) just because a task finished — write one only when the user asks for it, or when a task or project instruction requires it (e.g. the plan-mode plan file, created with Write when plan mode directs you to, or a changeset the repo mandates).
- Read before overwriting an existing file.
- Write ignores the Read/Edit line-number view. NEVER include line prefixes.
- Write outputs content literally, including supplied line endings: \n stays LF, \r\n stays CRLF.
- For new content too large for one call, overwrite the first chunk, then append subsequent chunks. Never chunk Write to modify an existing file.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` |  |
| `content` | `string` | Yes | `-` |  |
| `mode` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  path: z
    .string()
    .describe(
      'Path to the file to create, append to, or completely overwrite. Relative paths resolve against the working directory; a path outside the working directory must be absolute. Missing parent directories are created automatically.',
    ),
  content: z
    .string()
    .describe(
      'Raw full file content to write exactly as provided. This does not use the Read/Edit text view.',
    ),
  mode: z
    .enum(['overwrite', 'append'])
    .optional()
    .describe(
      'Write mode. Defaults to overwrite. append adds content to the end exactly as provided and does not add a newline.',
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Zod `*OutputSchema` declared alongside tool definition.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
z.object({
  bytesWritten: z.number().int().nonnegative(),
})
```

</details>
