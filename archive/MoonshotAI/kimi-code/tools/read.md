---
tool: read
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/os/read/read.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/os/read/read.md
  - packages/agent-core-v2/src/agent/tools/os/read/configSection.ts
  - packages/agent-core-v2/src/agent/tools/os/read/read.ts
  - packages/agent-core-v2/src/agent/tools/os/read/readTool.ts
schema_origin: markdown-and-zod
output_contract: structured-and-rendered
---

# `read`

## 1. Description（模型可见描述）

Read a UTF-8 or UTF-16 text file from the active environment's filesystem, or a `kimi-file://` attachment of this session.

The path may be a `kimi-file://` attachment reference. Its bytes come from the current session's storage, independently of the workspace environment. Next Read keeps the reference so pagination also works after a fork. For a binary attachment, the error includes a server-local path when available; a converter must be able to access that filesystem. ReadMediaFile accepts the same reference for images and videos.

If the user provides a concrete file path to a text file, call Read directly. Do not `Glob`, `ls`, or otherwise pre-check known text file paths; missing or invalid file paths return errors you can handle.

When you need several files, prefer to read them in parallel: emit multiple `Read` calls in a single response instead of reading one file per turn.

- Output is `<line-number>\t<content>` per line. A `<system>` status block may follow; it is not part of the file.
- Results are bounded by `max_chars`: ${DEFAULT_MAX_CHARS} by default, up to ${MAX_CHARS}.
- If the status block reports an incomplete range, continue with its `Next Read` arguments exactly. Do not answer from a partial page when the task requires the remaining content.
- After a successful `Edit`/`Write`, do not re-read solely to prove the write landed.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` |  |
| `line_offset` | `string` | No | `-` |  |
| `column_offset` | `integer` | No | `-` |  |
| `n_lines` | `string` | No | `-` |  |
| `max_chars` | `integer` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  path: z
    .string()
    .describe(
      'Path to a text file or a kimi-file:// attachment reference in the current session. Relative filesystem paths resolve against the working directory; a path outside the working directory must be absolute. Directories are not supported; use `ls` via Bash for a known directory, or Glob for pattern search.',
    ),
  line_offset: z
    .union([PositiveLineOffsetSchema, TailLineOffsetSchema])
    .optional()
    .describe(
      'The line number to start reading from. Omit to start at line 1. Negative values read from the end of the file (for example, -100 reads the last 100 lines).',
    ),
  column_offset: z.number().int().nonnegative().optional().describe(
    'Zero-based character offset within the first line of a forward read, excluding its line-number prefix. Uses JavaScript string length in the displayed text. Copy continuation arguments from the previous result to resume a long line.',
  ),
  n_lines: z
    .number()
    .int()
    .positive()
    .optional()
    .describe(
      'The number of lines to read. Omit to read toward the end of the file. Results are bounded by max_chars, with continuation arguments when the requested range is incomplete.',
    ),
  max_chars: z.number().int().positive().optional().describe(
    'Maximum characters in the returned text, including line numbers and status. Omit for the configured default; requests above the configured maximum are capped.',
  ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Zod `*OutputSchema` declared alongside tool definition.
- Model content formatted via `renderToolResultForModel(...)`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
z.object({
  content: z.string(),
  lineCount: z.number().int().nonnegative(),
})
```

</details>
