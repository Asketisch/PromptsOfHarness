---
tool: edit
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/edit.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/edit.ts
  - apps/zcode-cli/packages/contracts/src/tools/edit.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `edit`

## 1. Description（模型可见描述）

Performs exact string replacement in a file.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to modify |
| `old_string` | `string` | Yes | `-` | The text to replace |
| `new_string` | `string` | Yes | `-` | The text to replace it with (must be different from old_string) |
| `replace_all` | `string` | No | `false` | Replace all occurrences of old_string (default false) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  /**
   * The absolute path to the file to modify.
   */
  file_path: z
    .string()
    .describe("The absolute path to the file to modify"),
  /**
   * The text to replace
   */
  old_string: z.string().describe("The text to replace"),
  /**
   * The text to replace it with (must be different from old_string)
   */
  new_string: z
    .string()
    .describe("The text to replace it with (must be different from old_string)"),
  /**
   * Replace all occurrences of old_string (default false)
   */
  replace_all: semanticBoolean()
    .default(false)
    .optional()
    .describe("Replace all occurrences of old_string (default false)"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatEditModelContent()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const EditOutputSchema = z
  .object({
    filePath: z.string(),
    oldString: z.string(),
    newString: z.string(),
    originalFile: z.string(),
    structuredPatch: z.array(EditDiffHunkSchema),
    userModified: z.boolean(),
    replaceAll: z.boolean(),
    matchStrategy: z.string().optional(),
    matchCandidateCount: z.number().int().nonnegative().optional(),
    gitDiff: EditGitDiffSchema.optional(),
    perf: ToolExecutionTelemetrySchema.optional(),
  })
  .strict();
```

</details>
