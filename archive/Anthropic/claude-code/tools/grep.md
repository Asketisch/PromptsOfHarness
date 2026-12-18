---
tool: Grep
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
---

# `Grep`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `GrepInput` / `GrepOutput`.

### cloud-fable-5.2

Content search built on ripgrep. Prefer this over `grep`/`rg` via Bash — results integrate with the permission UI and file links.

- Rust regex syntax (e.g. "log.*Error", "function\s+\w+"). Ripgrep, not grep — escape literal braces (`interface\{\}`).
- Filter with `glob` (e.g. "**/*.tsx") or `type` (e.g. "js", "py", "rust").
- `output_mode`: "content" (matching lines), "files_with_matches" (paths only, default), or "count".
- `multiline: true` for patterns that span lines.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regular expression pattern to search for in file contents |
| `path` | `string` | No | `-` | File or directory to search in (rg PATH). Defaults to current working directory. |
| `glob` | `string` | No | `-` | Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob. Spaces, and commas outside braces, separate patterns: write ? for one in a name. |
| `output_mode` | `"content" | "files_with_matches" | "count"` | No | `-` | Output mode: "content" shows matching lines (supports -A/-B/-C context, -n line numbers, head_limit), "files_with_matches" shows file paths (supports head_limit), "count" shows matching lines per file, or matches if a multiline pattern can match a line break (supports head_limit). Defaults to "files_with_matches". |
| `context` | `number` | No | `-` | Number of lines to show before and after each match (rg -C). Requires output_mode: "content", ignored otherwise. |
| `type` | `string` | No | `-` | File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than glob for standard file types. |
| `head_limit` | `number` | No | `-` | Limit output to first N lines/entries, equivalent to "\| head -N". Works across all output modes: content (limits output lines), files_with_matches (limits file paths), count (limits count entries). Defaults to 250 when unspecified. Pass 0 for unlimited (use sparingly — large result sets waste context). |
| `offset` | `number` | No | `-` | Skip first N lines/entries before applying head_limit, equivalent to "\| tail -n +N \| head -N". Works across all output modes. Defaults to 0. |
| `multiline` | `boolean` | No | `-` | Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall). Default: false. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface GrepInput {
  /**
   * The regular expression pattern to search for in file contents
   */
  pattern: string;
  /**
   * File or directory to search in (rg PATH). Defaults to current working directory.
   */
  path?: string;
  /**
   * Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob. Spaces, and commas outside braces, separate patterns: write ? for one in a name.
   */
  glob?: string;
  /**
   * Output mode: "content" shows matching lines (supports -A/-B/-C context, -n line numbers, head_limit), "files_with_matches" shows file paths (supports head_limit), "count" shows matching lines per file, or matches if a multiline pattern can match a line break (supports head_limit). Defaults to "files_with_matches".
   */
  output_mode?: "content" | "files_with_matches" | "count";
  /**
   * Number of lines to show before each match (rg -B). Requires output_mode: "content", ignored otherwise.
   */
  "-B"?: number;
  /**
   * Number of lines to show after each match (rg -A). Requires output_mode: "content", ignored otherwise.
   */
  "-A"?: number;
  /**
   * Alias for context.
   */
  "-C"?: number;
  /**
   * Number of lines to show before and after each match (rg -C). Requires output_mode: "content", ignored otherwise.
   */
  context?: number;
  /**
   * Show line numbers in output (rg -n). Requires output_mode: "content", ignored otherwise. Defaults to true.
   */
  "-n"?: boolean;
  /**
   * Case insensitive search (rg -i)
   */
  "-i"?: boolean;
  /**
   * Print only the matched (non-empty) parts of each matching line, one match per output line (rg -o / --only-matching). Requires output_mode: "content", ignored otherwise. Defaults to false.
   */
  "-o"?: boolean;
  /**
   * File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than glob for standard file types.
   */
  type?: string;
  /**
   * Limit output to first N lines/entries, equivalent to "| head -N". Works across all output modes: content (limits output lines), files_with_matches (limits file paths), count (limits count entries). Defaults to 250 when unspecified. Pass 0 for unlimited (use sparingly — large result sets waste context).
   */
  head_limit?: number;
  /**
   * Skip first N lines/entries before applying head_limit, equivalent to "| tail -n +N | head -N". Works across all output modes. Defaults to 0.
   */
  offset?: number;
  /**
   * Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall). Default: false.
   */
  multiline?: boolean;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `GrepOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `mode` (`"content" | "files_with_matches" | "count"`), `numFiles` (`number`), `filenames` (`string[]`), `content` (`string`), `numLines` (`number`), `numMatches` (`number`), `totalFiles` (`number`), `totalLines` (`number`), `appliedLimit` (`number`), `appliedOffset` (`number`), `timedOut` (`boolean`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface GrepOutput {
  mode?: "content" | "files_with_matches" | "count";
  numFiles: number;
  filenames: string[];
  content?: string;
  numLines?: number;
  numMatches?: number;
  totalFiles?: number;
  totalLines?: number;
  appliedLimit?: number;
  appliedOffset?: number;
  timedOut?: boolean;
}
```

</details>
