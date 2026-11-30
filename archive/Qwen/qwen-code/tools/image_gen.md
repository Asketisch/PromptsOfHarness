---
tool: image_gen
harness: qwen-code
source_path: packages/core/src/tools/image-gen.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `image_gen`

## 1. Description（模型可见描述）

Generates a PNG image with the configured image model and saves it as a workspace artifact. Use size in width*height form when the user requests a specific aspect ratio.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `prompt` | `string` | Yes | `-` | Detailed text description of the image to generate. |
| `size` | `string` | No | `-` | Optional output size in width*height form, for example 1536*864. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          prompt: {
            type: 'string',
            minLength: 1,
            maxLength: MAX_PROMPT_CHARS,
            description: 'Detailed text description of the image to generate.',
          },
          size: {
            type: 'string',
            pattern: '^\\d+\\*\\d+$',
            description:
              'Optional output size in width*height form, for example 1536*864.',
          },
        },
        required: ['prompt'],
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Execute`
