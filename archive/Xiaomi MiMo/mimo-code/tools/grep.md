---
tool: grep
harness: mimo-code
source_path: packages/cli/src/tool/grep.ts
evidence_paths:
  - packages/cli/src/tool/grep.ts
  - packages/cli/src/tool/grep.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `grep`

## 1. Description（模型可见描述）

- Fast content search tool that works with any codebase size
- Searches file contents using regular expressions
- Supports full regex syntax (eg. "log.*Error", "function\s+\w+", etc.)
- Filter files by pattern with the include parameter (eg. "*.js", "*.{ts,tsx}")
- Returns file paths and line numbers with at least one match sorted by modification time
- Use this tool when you need to find files containing specific patterns
- If you need to identify/count the number of matches within files, use the Bash tool with `rg` (ripgrep) directly. Do NOT use the Grep tool.
- When you are doing an open-ended search that may require multiple rounds of globbing and grepping, use the Actor tool instead

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regex pattern to search for in file contents |
| `path` | `string` | No | `-` | The directory to search in. Defaults to the current working directory. |
| `include` | `string` | No | `-` | File pattern to include in the search (e.g. "*.js", "*.{ts,tsx}") |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
        pattern: z.string().describe("The regex pattern to search for in file contents"),
        path: z
          .string()
          .optional()
          .describe("The directory to search in. Defaults to the current working directory."),
        include: z.string().optional().describe('File pattern to include in the search (e.g. "*.js", "*.{ts,tsx}")'),
      })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
