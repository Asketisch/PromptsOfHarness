---
tool: lsp
harness: deepseek-harness
source_path: packages/lsp/tool-lsp/src/index.ts
evidence_paths:
  - packages/lsp/tool-lsp/src/index.ts
  - snapshots/session/lsp-definition/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `lsp`

## 1. Description（模型可见描述）

Query a language server for precise code navigation. operation is one of goToDefinition, findReferences, goToImplementation, hover. line and character are one-based UTF-16 cursor coordinates. findReferences includes the declaration.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `string` | Yes | `-` | goToDefinition, findReferences, goToImplementation, or hover. |
| `file_path` | `string` | Yes | `-` | The source file to query, relative to the workspace or absolute. |
| `line` | `number` | Yes | `-` | One-based line of the cursor. |
| `character` | `number` | Yes | `-` | One-based UTF-16 column of the cursor. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      operation: {
        type: 'string',
        required: true,
        enum: [...LSP_OPERATIONS],
        description: 'goToDefinition, findReferences, goToImplementation, or hover.',
      },
      file_path: { type: 'string', required: true, description: 'The source file to query, relative to the workspace or absolute.' },
      line: { type: 'number', required: true, description: 'One-based line of the cursor.' },
      character: { type: 'number', required: true, description: 'One-based UTF-16 column of the cursor.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        oneOf: [
          {
            type: 'object',
            additionalProperties: false,
            properties: {
              kind: { type: 'string', required: true, const: 'locations' },
              locations: {
                type: 'array',
                required: true,
                items: {
                  type: 'object',
                  additionalProperties: false,
                  properties: {
                    uri: { type: 'string', required: true },
                    range: { ...LSP_RANGE_OUTPUT_SCHEMA, required: true },
                  },
                },
              },
              resolvedWorkspaceUri: { type: 'string', required: true },
            },
          },
          {
            type: 'object',
            additionalProperties: false,
            properties: {
              kind: { type: 'string', required: true, const: 'hover' },
              hover: {
                required: true,
                oneOf: [
                  { type: 'null' },
                  {
                    type: 'object',
                    additionalProperties: false,
                    properties: {
                      contents: { type: 'string', required: true },
                      range: LSP_RANGE_OUTPUT_SCHEMA,
                    },
                  },
                ],
              },
            },
          },
        ],
      },
      render: (_args, value) => {
        switch (value.kind) {
          case 'locations':
            return [{ type: 'text', text: formatLocations(value.locations, value.resolvedWorkspaceUri, resolved.maxLocations, resolved.maxResultChars) }]
          case 'hover':
            return [{ type: 'text', text: formatHover(value.hover, resolved.maxResultChars) }]
          /* v8 ignore next -- exhaustive over the output schema's closed union; unreachable. */
          default:
            return assertNever(value, 'tool-lsp output')
        }
      },
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

Section `tool:lsp` (`packages/lsp/tool-lsp/src/index.ts`):

The lsp tool is no longer available. Its guidance no longer applies.

- Included in initial session snapshot `snapshots/session/lsp-definition/tool-schemas.expected.json`.
