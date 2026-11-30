---
tool: lsp
harness: qwen-code
source_path: packages/core/src/tools/lsp.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `lsp`

## 1. Description（模型可见描述）

LSP code intelligence (definitions, references, symbols, call hierarchy, diagnostics, code actions): resolves symbols, while grep_search/glob match text.

  Usage:
  - For the definition, references, implementations or callers of a symbol, use LSP rather than grep_search or glob.
  - goToDefinition, findReferences, hover, goToImplementation, prepareCallHierarchy require filePath + line + character (1-based).
  - documentSymbol and diagnostics require filePath.
  - workspaceSymbol requires query (use when user asks "where is X defined?" without specifying a file).
  - incomingCalls/outgoingCalls require callHierarchyItem from prepareCallHierarchy.
  - workspaceDiagnostics needs no parameters.
  - codeActions require filePath + range (line/character + endLine/endCharacter) and diagnostics/context as needed.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `string` | Yes | `-` | LSP operation to execute. |
| `filePath` | `string` | No | `-` | File path (absolute or workspace-relative). |
| `line` | `number` | No | `-` | 1-based line number for the target location. |
| `character` | `number` | No | `-` | 1-based character/column number for the target location. |
| `endLine` | `number` | No | `-` | 1-based end line number for range-based operations. |
| `endCharacter` | `number` | No | `-` | 1-based end character for range-based operations. |
| `includeDeclaration` | `boolean` | No | `-` | Include the declaration itself when looking up references. |
| `query` | `string` | No | `-` | Symbol query for workspace symbol search. |
| `callHierarchyItem` | `string` | No | `-` | Call hierarchy item for incoming/outgoing calls. |
| `serverName` | `string` | No | `-` | Optional LSP server name to target. |
| `limit` | `integer` | No | `-` | Optional maximum number of results to return. |
| `diagnostics` | `array` | No | `-` | Diagnostics for code action context. |
| `codeActionKinds` | `array` | No | `-` | Filter code actions by kind (quickfix, refactor, etc.). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          operation: {
            type: 'string',
            description: 'LSP operation to execute.',
            enum: [
              'goToDefinition',
              'findReferences',
              'hover',
              'documentSymbol',
              'workspaceSymbol',
              'goToImplementation',
              'prepareCallHierarchy',
              'incomingCalls',
              'outgoingCalls',
              'diagnostics',
              'workspaceDiagnostics',
              'codeActions',
            ],
          },
          filePath: {
            type: 'string',
            description: 'File path (absolute or workspace-relative).',
          },
          line: {
            type: 'number',
            description: '1-based line number for the target location.',
          },
          character: {
            type: 'number',
            description:
              '1-based character/column number for the target location.',
          },
          endLine: {
            type: 'number',
            description: '1-based end line number for range-based operations.',
          },
          endCharacter: {
            type: 'number',
            description: '1-based end character for range-based operations.',
          },
          includeDeclaration: {
            type: 'boolean',
            description:
              'Include the declaration itself when looking up references.',
          },
          query: {
            type: 'string',
            description: 'Symbol query for workspace symbol search.',
          },
          callHierarchyItem: {
            $ref: '#/definitions/LspCallHierarchyItem',
            description: 'Call hierarchy item for incoming/outgoing calls.',
          },
          serverName: {
            type: 'string',
            description: 'Optional LSP server name to target.',
          },
          limit: {
            type: 'integer',
            minimum: 1,
            description: 'Optional maximum number of results to return.',
          },
          diagnostics: {
            type: 'array',
            items: { $ref: '#/definitions/LspDiagnostic' },
            description: 'Diagnostics for code action context.',
          },
          codeActionKinds: {
            type: 'array',
            items: { type: 'string' },
            description:
              'Filter code actions by kind (quickfix, refactor, etc.).',
          },
        },
        required: ['operation'],
        definitions: {
          LspPosition: {
            type: 'object',
            properties: {
              line: { type: 'number' },
              character: { type: 'number' },
            },
            required: ['line', 'character'],
          },
          LspRange: {
            type: 'object',
            properties: {
              start: { $ref: '#/definitions/LspPosition' },
              end: { $ref: '#/definitions/LspPosition' },
            },
            required: ['start', 'end'],
          },
          LspCallHierarchyItem: {
            type: 'object',
            properties: {
              name: { type: 'string' },
              kind: { type: 'string' },
              rawKind: { type: 'number' },
              documentRevision: {
                type: 'string',
                description:
                  'Client freshness token. Echo unchanged; if absent or stale for a file URI, prepare call hierarchy again. Non-file items cannot be traversed; prepare at a file location instead.',
              },
              detail: { type: 'string' },
              uri: { type: 'string' },
              range: { $ref: '#/definitions/LspRange' },
              selectionRange: { $ref: '#/definitions/LspRange' },
              data: {},
              serverName: { type: 'string' },
            },
            required: ['name', 'uri', 'range', 'selectionRange'],
          },
          LspDiagnostic: {
            type: 'object',
            properties: {
              range: { $ref: '#/definitions/LspRange' },
              severity: {
                type: 'string',
                enum: ['error', 'warning', 'information', 'hint'],
              },
              code: { type: ['string', 'number'] },
              source: { type: 'string' },
              message: { type: 'string' },
              serverName: { type: 'string' },
            },
            required: ['range', 'message'],
          },
        },
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
