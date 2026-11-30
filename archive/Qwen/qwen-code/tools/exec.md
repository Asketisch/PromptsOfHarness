---
tool: exec
harness: qwen-code
source_path: packages/core/src/tools/exec.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `exec`

## 1. Description（模型可见描述）

Execute JavaScript in an isolated runtime. Use text(), image(), audio(), or generatedImage() to return output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `source` | `string` | Yes | `-` | JavaScript source to execute. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          source: {
            type: 'string',
            description: 'JavaScript source to execute.',
          },
        },
        required: ['source'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
