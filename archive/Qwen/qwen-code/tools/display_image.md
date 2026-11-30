---
tool: display_image
harness: qwen-code
source_path: packages/core/src/tools/display-image.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `display_image`

## 1. Description（模型可见描述）

Displays an existing workspace PNG in the user’s interactive terminal. Only the main agent can execute this tool. This is only a user-visible preview: it does not return image contents to you. Use read_file when you need to inspect or understand the image. The file_path must be absolute.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | Absolute path to a PNG inside the current workspace. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          file_path: {
            type: 'string',
            description: 'Absolute path to a PNG inside the current workspace.',
          },
        },
        required: ['file_path'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
