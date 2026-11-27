LSP code intelligence (definitions, references, symbols, call hierarchy, diagnostics, code actions): resolves symbols, while grep_search/glob match text.

  Usage:
  - For the definition, references, implementations or callers of a symbol, use LSP rather than grep_search or glob.
  - goToDefinition, findReferences, hover, goToImplementation, prepareCallHierarchy require filePath + line + character (1-based).
  - documentSymbol and diagnostics require filePath.
  - workspaceSymbol requires query (use when user asks "where is X defined?" without specifying a file).
  - incomingCalls/outgoingCalls require callHierarchyItem from prepareCallHierarchy.
  - workspaceDiagnostics needs no parameters.
  - codeActions require filePath + range (line/character + endLine/endCharacter) and diagnostics/context as needed.

---

## 描述 1

LSP operation to execute.

## 描述 2

File path (absolute or workspace-relative).

## 描述 3

1-based line number for the target location.

## 描述 4

1-based character/column number for the target location.

## 描述 5

1-based end line number for range-based operations.

## 描述 6

1-based end character for range-based operations.

## 描述 7

Include the declaration itself when looking up references.

## 描述 8

Symbol query for workspace symbol search.

## 描述 9

Call hierarchy item for incoming/outgoing calls.

## 描述 10

Optional LSP server name to target.

## 描述 11

Optional maximum number of results to return.

## 描述 12

Diagnostics for code action context.

## 描述 13

Filter code actions by kind (quickfix, refactor, etc.).

## 描述 14

Client freshness token. Echo unchanged; if absent or stale for a file URI, prepare call hierarchy again. Non-file items cannot be traversed; prepare at a file location instead.
