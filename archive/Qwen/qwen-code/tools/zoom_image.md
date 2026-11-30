---
tool: zoom_image
harness: qwen-code
source_path: packages/core/src/tools/zoom-image.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `zoom_image`

## 1. Description（模型可见描述）

Crops a region from a full-resolution static image and returns a magnified view. Coordinates are integers normalized from 0 to 1000 against the displayed image, with (0,0) at top-left and (1000,1000) at bottom-right. Use this when text, numbers, lines, or other details are too small to inspect confidently. You may call it repeatedly; coordinates always refer to the original full-resolution image, never to a previously returned view.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | Absolute path to a static PNG, JPEG, or WebP image. |
| `x1` | `integer` | Yes | `-` | Left edge in normalized image coordinates. |
| `y1` | `integer` | Yes | `-` | Top edge in normalized image coordinates. |
| `x2` | `integer` | Yes | `-` | Right edge in normalized image coordinates. |
| `y2` | `integer` | Yes | `-` | Bottom edge in normalized image coordinates. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          file_path: {
            type: 'string',
            description: 'Absolute path to a static PNG, JPEG, or WebP image.',
          },
          x1: {
            type: 'integer',
            minimum: 0,
            maximum: 1000,
            description: 'Left edge in normalized image coordinates.',
          },
          y1: {
            type: 'integer',
            minimum: 0,
            maximum: 1000,
            description: 'Top edge in normalized image coordinates.',
          },
          x2: {
            type: 'integer',
            minimum: 0,
            maximum: 1000,
            description: 'Right edge in normalized image coordinates.',
          },
          y2: {
            type: 'integer',
            minimum: 0,
            maximum: 1000,
            description: 'Bottom edge in normalized image coordinates.',
          },
        },
        required: ['file_path', 'x1', 'y1', 'x2', 'y2'],
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
