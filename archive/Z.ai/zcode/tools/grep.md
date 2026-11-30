---
tool: grep
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/grep.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/grep.ts
  - apps/zcode-cli/packages/contracts/src/tools/grep.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `grep`

## 1. Description（模型可见描述）

log.*Error

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regular expression pattern to search for in file contents |
| `path` | `string` | No | `-` |  |
| `glob` | `string` | No | `-` | Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob |
| `output_mode` | `string` | No | `-` |  |
| `-B` | `string` | No | `-` |  |
| `-A` | `string` | No | `-` |  |
| `-C` | `string` | No | `-` | Alias for context. |
| `context` | `string` | No | `-` |  |
| `-n` | `string` | No | `-` |  |
| `-i` | `boolean` | No | `-` | Case insensitive search (rg -i) |
| `-o` | `string` | No | `-` |  |
| `type` | `string` | No | `-` |  |
| `head_limit` | `string` | No | `-` |  |
| `offset` | `string` | No | `-` |  |
| `multiline` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  /**
   * Ripgrep-compatible regular expression pattern to search for in file contents.
   */
  pattern: z
    .string()
    .describe("The regular expression pattern to search for in file contents"),
  /**
   * Optional file or directory to search. Defaults to the current working directory.
   */
  path: z
    .string()
    .optional()
    .describe(
      "File or directory to search in (rg PATH). Defaults to current working directory.",
    ),
  /**
   * Glob pattern to filter files.
   */
  glob: z
    .string()
    .optional()
    .describe('Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob'),
  output_mode: z
    .enum(["content", "files_with_matches", "count"])
    .optional()
    .describe(
      'Output mode: "content" shows matching lines (supports -A/-B/-C context, -n line numbers, head_limit), "files_with_matches" shows file paths (supports head_limit), "count" shows match counts (supports head_limit). Defaults to "files_with_matches".',
    ),
  "-B": z
    .number()
    .optional()
    .describe(
      'Number of lines to show before each match (rg -B). Requires output_mode: "content", ignored otherwise.',
    ),
  "-A": z
    .number()
    .optional()
    .describe(
      'Number of lines to show after each match (rg -A). Requires output_mode: "content", ignored otherwise.',
    ),
  "-C": z
    .number()
    .optional()
    .describe("Alias for context."),
  context: z
    .number()
    .optional()
    .describe(
      'Number of lines to show before and after each match (rg -C). Requires output_mode: "content", ignored otherwise.',
    ),
  "-n": z
    .boolean()
    .optional()
    .describe(
      'Show line numbers in output (rg -n). Requires output_mode: "content", ignored otherwise. Defaults to true.',
    ),
  "-i": z.boolean().optional().describe("Case insensitive search (rg -i)"),
  "-o": z
    .boolean()
    .optional()
    .describe(
      'Print only the matched (non-empty) parts of each matching line, one match per output line (rg -o / --only-matching). Requires output_mode: "content", ignored otherwise. Defaults to false.',
    ),
  type: z
    .string()
    .optional()
    .describe(
      "File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than include for standard file types.",
    ),
  head_limit: z
    .number()
    .optional()
    .describe(
      'Limit output to first N lines/entries, equivalent to "| head -N". Works across all output modes: content (limits output lines), files_with_matches (limits file paths), count (limits count entries). Defaults to 250 when unspecified. Pass 0 for unlimited (use sparingly — large result sets waste context).',
    ),
  offset: z
    .number()
    .optional()
    .describe(
      'Skip first N lines/entries before applying head_limit, equivalent to "| tail -n +N | head -N". Works across all output modes. Defaults to 0.',
    ),
  multiline: z
    .boolean()
    .optional()
    .describe(
      "Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall). Default: false.",
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatGrepModelContent()`, `formatLimitInfo()`, `formatContentEntry()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const GrepOutputSchema = z
  .object({
    mode: z.enum(["content", "files_with_matches", "count"]),
    durationMs: z.number().int().nonnegative(),
    numFiles: z.number().int().nonnegative(),
    filenames: z.array(z.string()),
    content: z.string().optional(),
    numLines: z.number().int().nonnegative().optional(),
    numMatches: z.number().int().nonnegative().optional(),
    truncated: z.boolean(),
    appliedLimit: z.number().int().nonnegative().optional(),
    appliedOffset: z.number().int().nonnegative().optional(),
  })
  .strict();
```

</details>
