---
tool: Write
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - desktop-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `Write`

## 1. Description（模型可见描述）

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `FileWriteInput` / `FileWriteOutput`.

### cloud-fable-5.1

Writes a file to the local filesystem, overwriting if one exists.

When to use: creating a new file, or fully replacing one you've already Read. Overwriting an existing file you haven't Read will fail. For partial changes, use Edit instead.

### haiku-4.5

Writes a file to the local filesystem.

Usage:
- This tool will overwrite the existing file if there is one at the provided path.
- If this is an existing file, you MUST use the Read tool first to read the file's contents. This tool will fail if you did not read the file first.
- Prefer the Edit tool for modifying existing files — it only sends the diff. Only use this tool to create new files or for complete rewrites.
- NEVER create documentation files (*.md) or README files unless explicitly requested by the User.
- Only use emojis if the user explicitly requests it. Avoid writing emojis to files unless asked.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to write (must be absolute, not relative) |
| `content` | `string` | Yes | `-` | The content to write to the file |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface FileWriteInput {
  /**
   * The absolute path to the file to write (must be absolute, not relative)
   */
  file_path: string;
  /**
   * The content to write to the file
   */
  content: string;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `FileWriteOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `type` (`"create" | "update"`), `filePath` (`string`), `content` (`string`), `structuredPatch` (`{ oldStart: number; oldLines: number; newStart: number; newLines: number; lines: string...`), `originalFile` (`string | null`), `gitDiff` (`{ filename: string; status: "modified" | "added"; additions: number; deletions: number;...`), `userModified` (`boolean`), `staged` (`boolean`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface FileWriteOutput {
  /**
   * Whether a new file was created or an existing file was updated
   */
  type: "create" | "update";
  /**
   * The path to the file that was written
   */
  filePath: string;
  /**
   * The content that was written to the file
   */
  content: string;
  /**
   * Diff patch showing the changes (empty when nothing changed, the diff timed out, or — with originalFile null on an update — the previous content was too large to diff)
   */
  structuredPatch: {
    oldStart: number;
    oldLines: number;
    newStart: number;
    newLines: number;
    lines: string[];
  }[];
  /**
   * The original file content before the write (null for new files, or when the previous content was too large to include)
   */
  originalFile: string | null;
  gitDiff?: {
    filename: string;
    status: "modified" | "added";
    additions: number;
    deletions: number;
    changes: number;
    patch: string;
    /**
     * GitHub owner/repo when available
     */
    repository?: string | null;
  };
  /**
   * True when the user edited the proposed content in the permission dialog before accepting
   */
  userModified?: boolean;
  /**
   * True when the write was held for the machine owner to review instead of written; the file is unchanged
   */
  staged?: boolean;
}
```

</details>
