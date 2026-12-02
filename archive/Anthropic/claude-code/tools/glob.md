---
tool: Glob
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
---

# `Glob`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `GlobInput` / `GlobOutput`.

### cloud-fable-5.1

Fast file pattern matching. Supports glob patterns like "**/*.js" or "src/**/*.ts". Returns matching file paths sorted by modification time.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The glob pattern to match files against |
| `path` | `string` | No | `-` | The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter "undefined" or "null" - simply omit it for the default behavior. Must be a valid directory path if provided. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface GlobInput {
  /**
   * The glob pattern to match files against
   */
  pattern: string;
  /**
   * The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter "undefined" or "null" - simply omit it for the default behavior. Must be a valid directory path if provided.
   */
  path?: string;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `GlobOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `durationMs` (`number`), `numFiles` (`number`), `filenames` (`string[]`), `truncated` (`boolean`), `totalMatches` (`number`), `countIsComplete` (`boolean`), `timedOut` (`boolean`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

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
