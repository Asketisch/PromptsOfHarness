---
tool: Grep
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.2.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
---

# `Grep`

## 1. Description（模型可见描述）

### cloud-fable-5.2

Content search built on ripgrep. Prefer this over `grep`/`rg` via Bash — results integrate with the permission UI and file links.

- Full regex syntax (e.g. "log.*Error", "function\s+\w+"). Ripgrep, not grep — escape literal braces (`interface\{\}`).
- Filter with `glob` (e.g. "**/*.tsx") or `type` (e.g. "js", "py", "rust").
- `output_mode`: "content" (matching lines), "files_with_matches" (paths only, default), or "count".
- `multiline: true` for patterns that span lines.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `GrepInput` / `GrepOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regular expression pattern to search for in file contents |
| `path` | `string` | No | `-` | File or directory to search in (rg PATH). Defaults to current working directory. |
| `glob` | `string` | No | `-` | Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob |
| `output_mode` | `string (`content`, `files_with_matches`, `count`)` | No | `-` | Output mode: "content" shows matching lines (supports -A/-B/-C context, -n line numbers, head_limit), "files_with_matches" shows file paths (supports head_limit), "count" shows match counts (supports head_limit). Defaults to "files_with_matches". |
| `-B` | `number` | No | `-` | Number of lines to show before each match (rg -B). Requires output_mode: "content", ignored otherwise. |
| `-A` | `number` | No | `-` | Number of lines to show after each match (rg -A). Requires output_mode: "content", ignored otherwise. |
| `-C` | `number` | No | `-` | Alias for context. |
| `context` | `number` | No | `-` | Number of lines to show before and after each match (rg -C). Requires output_mode: "content", ignored otherwise. |
| `-n` | `boolean` | No | `-` | Show line numbers in output (rg -n). Requires output_mode: "content", ignored otherwise. Defaults to true. |
| `-i` | `boolean` | No | `-` | Case insensitive search (rg -i) |
| `-o` | `boolean` | No | `-` | Print only the matched (non-empty) parts of each matching line, one match per output line (rg -o / --only-matching). Requires output_mode: "content", ignored otherwise. Defaults to false. |
| `type` | `string` | No | `-` | File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than include for standard file types. |
| `head_limit` | `number` | No | `-` | Limit output to first N lines/entries, equivalent to "\| head -N". Works across all output modes: content (limits output lines), files_with_matches (limits file paths), count (limits count entries). Defaults to 250 when unspecified. Pass 0 for unlimited (use sparingly — large result sets waste context). |
| `offset` | `number` | No | `-` | Skip first N lines/entries before applying head_limit, equivalent to "\| tail -n +N \| head -N". Works across all output modes. Defaults to 0. |
| `multiline` | `boolean` | No | `-` | Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall). Default: false. |
| `_host` | `string` | No | `-` | Optional. Name of an attached machine to run this tool call on; omit it to run in this session's own environment (the default). Use only a name this session listed as attached; the result says where it ran. Choose per call by which machine the command or file path concerns; the attached-machines note says what lives where and which are reachable now. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "pattern": {
      "description": "The regular expression pattern to search for in file contents",
      "type": "string"
    },
    "path": {
      "description": "File or directory to search in (rg PATH). Defaults to current working directory.",
      "type": "string"
    },
    "glob": {
      "description": "Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") - maps to rg --glob",
      "type": "string"
    },
    "output_mode": {
      "description": "Output mode: "content" shows matching lines (supports -A/-B/-C context, -n line numbers, head_limit), "files_with_matches" shows file paths (supports head_limit), "count" shows match counts (supports head_limit). Defaults to "files_with_matches".",
      "type": "string",
      "enum": [
        "content",
        "files_with_matches",
        "count"
      ]
    },
    "-B": {
      "description": "Number of lines to show before each match (rg -B). Requires output_mode: "content", ignored otherwise.",
      "type": "number"
    },
    "-A": {
      "description": "Number of lines to show after each match (rg -A). Requires output_mode: "content", ignored otherwise.",
      "type": "number"
    },
    "-C": {
      "description": "Alias for context.",
      "type": "number"
    },
    "context": {
      "description": "Number of lines to show before and after each match (rg -C). Requires output_mode: "content", ignored otherwise.",
      "type": "number"
    },
    "-n": {
      "description": "Show line numbers in output (rg -n). Requires output_mode: "content", ignored otherwise. Defaults to true.",
      "type": "boolean"
    },
    "-i": {
      "description": "Case insensitive search (rg -i)",
      "type": "boolean"
    },
    "-o": {
      "description": "Print only the matched (non-empty) parts of each matching line, one match per output line (rg -o / --only-matching). Requires output_mode: "content", ignored otherwise. Defaults to false.",
      "type": "boolean"
    },
    "type": {
      "description": "File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than include for standard file types.",
      "type": "string"
    },
    "head_limit": {
      "description": "Limit output to first N lines/entries, equivalent to "| head -N". Works across all output modes: content (limits output lines), files_with_matches (limits file paths), count (limits count entries). Defaults to 250 when unspecified. Pass 0 for unlimited (use sparingly — large result sets waste context).",
      "type": "number"
    },
    "offset": {
      "description": "Skip first N lines/entries before applying head_limit, equivalent to "| tail -n +N | head -N". Works across all output modes. Defaults to 0.",
      "type": "number"
    },
    "multiline": {
      "description": "Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall). Default: false.",
      "type": "boolean"
    },
    "_host": {
      "description": "Optional. Name of an attached machine to run this tool call on; omit it to run in this session's own environment (the default). Use only a name this session listed as attached; the result says where it ran. Choose per call by which machine the command or file path concerns; the attached-machines note says what lives where and which are reachable now.",
      "type": "string"
    }
  },
  "required": [
    "pattern"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `GrepOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `mode` (`"content" | "files_with_matches" | "count"`), `numFiles` (`number`), `filenames` (`string[]`), `content` (`string`), `numLines` (`number`), `numMatches` (`number`), `totalFiles` (`number`), `totalLines` (`number`), `appliedLimit` (`number`), `appliedOffset` (`number`), `timedOut` (`boolean`)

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
