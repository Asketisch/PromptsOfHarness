---
tool: document_render
harness: deepseek-harness
source_path: packages/document/tool-document/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `document_render`

## 1. Description（模型可见描述）

Render document pages, slides, or worksheet areas as images you can view.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        type: 'object', additionalProperties: false,
        properties: {
          operation: { type: 'string', const: 'render', required: true },
          path: { type: 'string', required: true, description: 'Canonical absolute input path.' },
          pageCount: { type: 'integer', required: true, description: 'Pages or slides of a document, or visible worksheets.' },
          dpi: { type: 'integer', required: true },
          images: { type: 'array', required: true, items: IMAGE_SCHEMA },
          missingFonts: MISSING_FONTS_SCHEMA,
          renderer: { type: 'string', enum: RENDERERS, required: true },
        },
      },
      render: (_args, value) => renderImagesContent(value),
      presentationMeta: (_args, value) => ({ path: value.path }),
    }
```

</details>
