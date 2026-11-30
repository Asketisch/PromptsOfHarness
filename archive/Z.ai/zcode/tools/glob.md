---
tool: glob
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/glob.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/glob.ts
  - apps/zcode-cli/packages/contracts/src/tools/glob.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `glob`

## 1. Description（模型可见描述）

Fast file pattern matching. Supports glob patterns like "**/*.js" or "src/**/*.ts". Returns matching file paths sorted by modification time.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The glob pattern to match files against |
| `path` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  /**
   * The glob pattern to match files against.
   */
  pattern: z.string().describe("The glob pattern to match files against"),
  /**
   * Optional directory to search. Defaults to the current working directory.
   */
  path: z
    .string()
    .optional()
    .describe(
      'The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter "undefined" or "null" - simply omit it for the default behavior. Must be a valid directory path if provided.',
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatGlobModelContent()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const GlobOutputSchema = z
  .object({
    durationMs: z.number().int().nonnegative(),
    numFiles: z.number().int().nonnegative(),
    filenames: z.array(z.string()),
    truncated: z.boolean(),
  })
  .strict();
```

</details>
