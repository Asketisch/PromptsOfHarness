---
tool: Glob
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

# `Glob`

## 1. Description（模型可见描述）

### cloud-fable-5.2

Fast file pattern matching. Supports glob patterns like "**/*.js" or "src/**/*.ts". Returns matching file paths sorted by modification time.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `GlobInput` / `GlobOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The glob pattern to match files against |
| `path` | `string` | No | `-` | The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter "undefined" or "null" - simply omit it for the default behavior. Must be a valid directory path if provided. |
| `_host` | `string` | No | `-` | Optional. Name of an attached machine to run this tool call on; omit it to run in this session's own environment (the default). Use only a name this session listed as attached; the result says where it ran. Choose per call by which machine the command or file path concerns; the attached-machines note says what lives where and which are reachable now. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "pattern": {
      "description": "The glob pattern to match files against",
      "type": "string"
    },
    "path": {
      "description": "The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter "undefined" or "null" - simply omit it for the default behavior. Must be a valid directory path if provided.",
      "type": "string"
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
- Typed contract `GlobOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `durationMs` (`number`), `numFiles` (`number`), `filenames` (`string[]`), `truncated` (`boolean`), `totalMatches` (`number`), `countIsComplete` (`boolean`), `timedOut` (`boolean`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface GlobOutput {
  /**
   * Time taken to execute the search in milliseconds
   */
  durationMs: number;
  /**
   * Number of file paths returned (after any truncation)
   */
  numFiles: number;
  /**
   * Array of file paths that match the pattern
   */
  filenames: string[];
  /**
   * Whether results were truncated (limited to 100 files)
   */
  truncated: boolean;
  /**
   * Total number of matching files before truncation. A lower bound when countIsComplete is false. Absent on results persisted by CLI versions predating this field.
   */
  totalMatches?: number;
  /**
   * Whether totalMatches is the exact total (true) or a floor because the underlying search truncated its own output (false). Absent on results persisted by CLI versions predating this field.
   */
  countIsComplete?: boolean;
  /**
   * True when the time limit stopped the search after these paths were read, so more matches may exist. Absent otherwise.
   */
  timedOut?: boolean;
}
```

</details>
