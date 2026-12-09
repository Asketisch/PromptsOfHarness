---
tool: edit
harness: qwen-code
source_path: packages/core/src/tools/edit.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `edit`

## 1. Description（模型可见描述）

Replaces exact text in a file. Read the file's current contents with ${ReadFileTool.Name} before replacing text. Use an absolute path and pass literal old and new text, preserving whitespace and indentation.

By default, include enough context for one exact match. No match is an error. Multiple matches are an error unless `replace_all` is true, which replaces every occurrence.

The user may modify `new_string`. The response reports any such change.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to modify. Must start with '/'. |
| `old_string` | `string` | Yes | `-` | The exact literal text to replace, preferably unescaped. For single replacements (default), include enough context to uniquely identify the target, matching whitespace and indentation precisely. If this string is not the exact literal text (i.e. you escaped it) or does not match exactly, the tool will fail. |
| `new_string` | `string` | Yes | `-` | The exact literal text to replace `old_string` with, preferably unescaped. Provide the EXACT text. Ensure the resulting code is correct and idiomatic. |
| `replace_all` | `boolean` | No | `-` | Replace all occurrences of old_string (default false). |
| `record_as_artifact` | `boolean` | No | `-` | Refresh existing only. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          file_path: {
            description:
              "The absolute path to the file to modify. Must start with '/'.",
            type: 'string',
          },
          old_string: {
            description:
              'The exact literal text to replace, preferably unescaped. For single replacements (default), include enough context to uniquely identify the target, matching whitespace and indentation precisely. If this string is not the exact literal text (i.e. you escaped it) or does not match exactly, the tool will fail.',
            type: 'string',
          },
          new_string: {
            description:
              'The exact literal text to replace `old_string` with, preferably unescaped. Provide the EXACT text. Ensure the resulting code is correct and idiomatic.',
            type: 'string',
          },
          replace_all: {
            type: 'boolean',
            description:
              'Replace all occurrences of old_string (default false).',
          },
          record_as_artifact: {
            type: 'boolean',
            description: 'Refresh existing only.',
          },
        },
        required: ['file_path', 'old_string', 'new_string'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Edit`
