---
tool: list_directory
harness: qwen-code
source_path: packages/core/src/tools/ls.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `list_directory`

## 1. Description（模型可见描述）

Lists the names of files and subdirectories directly within a specified directory path. Can optionally ignore entries matching provided glob patterns.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | The absolute path to the directory to list (must be absolute, not relative) |
| `ignore` | `string` | No | `-` | List of glob patterns to ignore |
| `file_filtering_options` | `object` | No | `-` | Optional: Whether to respect ignore patterns from .gitignore, .qwenignore, and configured custom Qwen ignore files |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          path: {
            description:
              'The absolute path to the directory to list (must be absolute, not relative)',
            type: 'string',
          },
          ignore: {
            description: 'List of glob patterns to ignore',
            items: {
              type: 'string',
            },
            type: 'array',
          },
          file_filtering_options: {
            description:
              'Optional: Whether to respect ignore patterns from .gitignore, .qwenignore, and configured custom Qwen ignore files',
            type: 'object',
            properties: {
              respect_git_ignore: {
                description:
                  'Optional: Whether to respect .gitignore patterns when listing files. Only available in git repositories. Defaults to true.',
                type: 'boolean',
              },
              respect_qwen_ignore: {
                description:
                  'Optional: Whether to respect .qwenignore and configured custom Qwen ignore file patterns when listing files. Defaults to true.',
                type: 'boolean',
              },
            },
          },
        },
        required: ['path'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Search`
