---
tool: lsp
harness: mimo-code
source_path: packages/cli/src/tool/lsp.ts
evidence_paths:
  - packages/cli/src/tool/lsp.ts
  - packages/cli/src/tool/lsp.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `lsp`

## 1. Description（模型可见描述）

Interact with Language Server Protocol (LSP) servers to get code intelligence features.

Supported operations:
- goToDefinition: Find where a symbol is defined
- findReferences: Find all references to a symbol
- hover: Get hover information (documentation, type info) for a symbol
- documentSymbol: Get all symbols (functions, classes, variables) in a document
- workspaceSymbol: Search for symbols across the entire workspace
- goToImplementation: Find implementations of an interface or abstract method
- prepareCallHierarchy: Get call hierarchy item at a position (functions/methods)
- incomingCalls: Find all functions/methods that call the function at a position
- outgoingCalls: Find all functions/methods called by the function at a position

All operations require:
- file_path: The file to operate on
- line: The line number (1-based, as shown in editors)
- character: The character offset (1-based, as shown in editors)

Note: LSP servers must be configured for the file type. If no server is available, an error will be returned.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `string` | Yes | `-` | The LSP operation to perform |
| `file_path` | `string` | Yes | `-` | Path to the file |
| `line` | `integer` | Yes | `-` | The line number (1-based, as shown in editors) |
| `character` | `integer` | Yes | `-` | The character offset (1-based, as shown in editors) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
        operation: z.enum(operations).describe("The LSP operation to perform"),
        file_path: z.string().describe("Path to the file"),
        line: z.number().int().min(1).describe("The line number (1-based, as shown in editors)"),
        character: z.number().int().min(1).describe("The character offset (1-based, as shown in editors)"),
      })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
