---
tool: write_file
harness: qwen-code
source_path: packages/core/src/tools/write-file.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `write_file`

## 1. Description（模型可见描述）

Writes content to a specified file in the local filesystem. A request to create or generate a file does not establish that the target path is new. Unless the target's absence or current text contents have already been established in this session, you MUST use the ${ToolNames.READ_FILE} tool first; if the file does not exist, then create it. With prior-read enforcement enabled, blind overwrites are rejected. The file_path argument MUST be an absolute path. Always construct it by combining the project root with the file's relative path (e.g. project root '/path/to/project/' + relative 'foo/bar.txt' = '/path/to/project/foo/bar.txt'). If the user provides a relative path, resolve it against the project root first.

${WRITE_FILE_ARTIFACT_DESCRIPTION}

The user has the ability to modify `content`. If modified, this will be stated in the response.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to write to (e.g., '/home/user/project/file.txt'). Relative paths are not supported. |
| `content` | `string` | Yes | `-` | The content to write to the file. |
| `record_as_artifact` | `boolean` | No | `-` | Set false to skip creating a session artifact. An artifact the session already has for this path is still refreshed. Defaults to true for artifact-like extensions. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          file_path: {
            description:
              "The absolute path to the file to write to (e.g., '/home/user/project/file.txt'). Relative paths are not supported.",
            type: 'string',
          },
          content: {
            description: 'The content to write to the file.',
            type: 'string',
          },
          record_as_artifact: {
            description:
              'Set false to skip creating a session artifact. An artifact the session already has for this path is still refreshed. Defaults to true for artifact-like extensions.',
            type: 'boolean',
          },
        },
        required: ['file_path', 'content'],
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Edit`
