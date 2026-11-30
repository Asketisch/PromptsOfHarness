---
tool: glob
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/os/glob/glob.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/os/glob/glob.md
  - packages/agent-core-v2/src/agent/tools/os/glob/glob.ts
  - packages/agent-core-v2/src/agent/tools/os/glob/globTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `glob`

## 1. Description（模型可见描述）

Find files by glob pattern, sorted by modification time (most recent first).

Powered by ripgrep. Matches are files only — directories themselves are never listed; to find a directory, glob for a file inside it (e.g. `**/fixtures/**`).

Good patterns:
- `*.ts` — recursive from the search root; `src/*.ts` — only directly inside `src/`
- `src/**/*.ts` — recursive beneath `src/`
- `*.{ts,tsx}` and `{src,test}/**/*.ts` — brace expansion

Follow returned continuation offsets with unchanged search arguments. If results are partial, narrow the search and retry.

Avoid broad searches in dependency or build-output directories, especially with `include_ignored`; prefer a narrow `path` or `pattern`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | Glob pattern to match files. |
| `head_limit` | `string` | No | `-` |  |
| `offset` | `string` | No | `-` |  |
| `path` | `string` | No | `-` |  |
| `include_ignored` | `string` | No | `-` |  |
| `include_dirs` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  pattern: z.string().describe('Glob pattern to match files.'),
  head_limit: z
    .number()
    .int()
    .nonnegative()
    .optional()
    .describe(
      'Maximum number of matching paths to return after offset. Defaults to 100. Pass 0 to remove the match-count limit. The character limit still applies: large pages are saved for Read, and a continuation offset is provided when more paths remain. Search time and output capture limits still apply.',
    ),
  offset: z
    .number()
    .int()
    .nonnegative()
    .optional()
    .describe(
      'Number of matching paths to skip. Defaults to 0. Each call searches the current filesystem again; changes can shift results between pages.',
    ),
  path: z
    .string()
    .optional()
    .describe(
      'Directory to search. Accepts an absolute path, or a path relative to the current working directory. Defaults to the current working directory.',
    ),
  include_ignored: z
    .boolean()
    .optional()
    .describe(
      'Also match files excluded by ignore files such as `.gitignore`, `.ignore`, and `.rgignore` (for example `node_modules` or build outputs). Sensitive files (such as `.env`) remain filtered out for safety. VCS metadata directories (`.git` and similar) are always skipped, even when this is true. Defaults to false.',
    ),
  include_dirs: z
    .boolean()
    .optional()
    .describe(
      'Deprecated and ignored. Results are always files-only — directories are never listed. Accepted only so older calls that still pass this flag are not rejected by parameter validation.',
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
