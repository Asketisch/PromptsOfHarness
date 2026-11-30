---
tool: read
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/read.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/read.ts
  - apps/zcode-cli/packages/contracts/src/tools/read.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `read`

## 1. Description（模型可见描述）

Reads a file from the local filesystem.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to read |
| `offset` | `string` | No | `-` |  |
| `limit` | `string` | No | `-` |  |
| `pages` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  /**
   * The absolute path to the file to read.
   */
  file_path: z.string().describe("The absolute path to the file to read"),
  /**
   * The line number to start reading from. Only provide if the file is too large to read at once
   */
  offset: z
    .number()
    .int()
    .nonnegative()
    .max(Number.MAX_SAFE_INTEGER)
    .optional()
    .describe(
      "The line number to start reading from. Only provide if the file is too large to read at once",
    ),
  /**
   * The number of lines to read. Only provide if the file is too large to read at once.
   */
  limit: z
    .number()
    .int()
    .positive()
    .max(Number.MAX_SAFE_INTEGER)
    .optional()
    .describe(
      "The number of lines to read. Only provide if the file is too large to read at once.",
    ),
})

// Extended:
ReadProviderInputBaseSchema.extend({
  pages: z.string().optional().describe(READ_PDF_PAGES_DESCRIPTION),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatReadModelContent()`, `formatReadOutput()`, `formatReadTextToolResult()`, `formatReadImageOutput()`, `formatReadVideoOutput()`, `stringifyReadOutputFallback()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const ReadTextOutputSchema = z
  .object({
    type: z.literal("text"),
    filePath: z.string(),
    content: z.string(),
    numLines: z.number().int().nonnegative(),
    startLine: z.number().int().nonnegative(),
    totalLines: z.number().int().nonnegative(),
    sizeBytes: z.number().int().nonnegative().optional(),
    bytesRead: z.number().int().nonnegative().optional(),
    truncated: z.boolean().optional(),
    truncatedByTokenCap: z.boolean().optional(),
    partialViewNotice: z.string().optional(),
  })
  .strict();
```

</details>
