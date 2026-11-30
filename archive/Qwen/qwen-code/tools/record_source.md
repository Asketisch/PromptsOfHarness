---
tool: record_source
harness: qwen-code
source_path: packages/core/src/tools/record-source.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `record_source`

## 1. Description（模型可见描述）

Adds a file or HTTP(S) link to this session reference list. Registration stores metadata only: it does not read or send resource contents, and does not prove the assistant used the reference. Use record_artifact for newly produced deliverables.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | `string` | Yes | `-` |  |
| `description` | `string` | No | `-` |  |
| `locator` | `object` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        additionalProperties: false,
        required: ['title', 'locator'],
        properties: {
          title: { type: 'string', maxLength: 200 },
          description: { type: 'string', maxLength: 1000 },
          locator: {
            oneOf: [
              {
                type: 'object',
                additionalProperties: false,
                required: ['type', 'workspacePath'],
                properties: {
                  type: { type: 'string', const: 'workspace_file' },
                  workspacePath: { type: 'string', maxLength: 500 },
                },
              },
              {
                type: 'object',
                additionalProperties: false,
                required: ['type', 'url'],
                properties: {
                  type: { type: 'string', const: 'url' },
                  url: { type: 'string', maxLength: 2048 },
                },
              },
            ],
          },
        },
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
