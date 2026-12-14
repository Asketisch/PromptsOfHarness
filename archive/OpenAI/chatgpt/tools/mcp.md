---
tool: mcp
harness: chatgpt
source_path: OpenAI/tools/mcp-tool.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `mcp`

## 1. Description（模型可见描述）

# Tools

Tools are grouped by namespace where each namespace has one or more tools defined. By default, the input for each tool call is a JSON object. If the tool schema has the word 'FREEFORM' input type, you should strictly follow the function description and instructions for the input format. It should not be JSON unless explicitly instructed by the function description or system/developer instructions.

## Namespace: mcp_deepwiki

### Target channel: commentary

### Tool definitions

**ask_wiki_question**

```ts
// Ask any question about a GitHub repository's codebase and get an AI-powered answer
// grounded in its DeepWiki.
type ask_wiki_question = (_: {
  // GitHub repository or list of repositories (max 10) in owner/repo format.
  repoName: string | string[],
  // The question to ask about the repository.
  question: string,
}) => any;
```

**read_wiki_contents**

```ts
// View documentation about a GitHub repository.
type read_wiki_contents = (_: {
  // GitHub repository in owner/repo format (e.g. "facebook/react").
  repoName: string,
}) => any;
```

**read_wiki_structure**

```ts
// Get a list of documentation topics for a GitHub repository.
type read_wiki_structure = (_: {
  // GitHub repository in owner/repo format (e.g. "facebook/react").
  repoName: string,
}) => any;
```

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
