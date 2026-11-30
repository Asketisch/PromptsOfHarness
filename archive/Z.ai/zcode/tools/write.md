---
tool: write
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/write.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/write.ts
  - apps/zcode-cli/packages/contracts/src/tools/write.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `write`

## 1. Description（模型可见描述）

[
  "Writes a file to the local filesystem

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to write (must be absolute, not relative) |
| `content` | `string` | Yes | `-` | The content to write to the file |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  /**
   * The absolute path to the file to write.
   */
  file_path: z
    .string()
    .describe("The absolute path to the file to write (must be absolute, not relative)"),
  /**
   * The content to write to the file
   */
  content: z.string().describe("The content to write to the file"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatWriteModelContent()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const WriteOutputSchema = z
  .object({
    type: z.enum(["create", "update"]),
    filePath: z.string(),
    content: z.string(),
    structuredPatch: z.array(WriteDiffHunkSchema),
    originalFile: z.string().nullable(),
    gitDiff: WriteGitDiffSchema.optional(),
    userModified: z.boolean().optional(),
    perf: ToolExecutionTelemetrySchema.optional(),
  })
  .strict();
```

</details>
