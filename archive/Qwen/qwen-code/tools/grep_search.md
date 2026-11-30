---
tool: grep_search
harness: qwen-code
source_path: packages/core/src/tools/grep.ts
evidence_paths:
  - packages/core/src/tools/grep.ts
  - packages/core/src/tools/ripGrep.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `grep_search`

## 1. Description（模型可见描述）

### grep_search

A powerful search tool for finding patterns in files

  Usage:
  - ALWAYS use Grep for search tasks. NEVER invoke `grep` or `rg` as a Bash command. The Grep tool has been optimized for correct permissions and access.
  - Supports full regex syntax (e.g., "log.*Error", "function\s+\w+")
  - Filter files with glob parameter (e.g., "*.js", "**/*.tsx")
  - Case-insensitive by default

### grep_search

A powerful search tool built on ripgrep

  Usage:
  - ALWAYS use Grep for search tasks. NEVER invoke `grep` or `rg` as a Bash command. The Grep tool has been optimized for correct permissions and access.
  - Supports full regex syntax (e.g., "log.*Error", "function\s+\w+")
  - Filter files with glob parameter (e.g., "*.js", "**/*.tsx")
  - Pattern syntax: Uses ripgrep (not grep) - special regex characters need escaping (use `interface\{\}` to find `interface{}` in Go code)

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regular expression pattern to search for in file contents |
| `glob` | `string` | No | `-` | Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}") |
| `path` | `string` | No | `-` | File or directory to search in. Defaults to current working directory. |
| `limit` | `integer` | No | `-` | Limit output to first N matching lines. Must be a positive integer. Optional - shows all matches if not specified. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          pattern: {
            type: 'string',
            description:
              'The regular expression pattern to search for in file contents',
          },
          glob: {
            type: 'string',
            description:
              'Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}")',
          },
          path: {
            type: 'string',
            description:
              'File or directory to search in. Defaults to current working directory.',
          },
          limit: {
            type: 'integer',
            minimum: 1,
            description:
              'Limit output to first N matching lines. Must be a positive integer. Optional - shows all matches if not specified.',
          },
        },
        required: ['pattern'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Search`
