---
tool: listmcpresourcestool
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-listmcpresourcestool-prompt.md
evidence_paths:
  - system-prompts/tool-description-listmcpresourcestool-prompt.md
  - system-prompts/tool-description-listmcpresourcestool.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `listmcpresourcestool`

## 1. Description（模型可见描述）

### listmcpresourcestool-prompt

<!--
name: "Tool Description: ListMcpResourcesTool prompt"
description: "Tool prompt for listing MCP resources and explaining the optional server parameter"
ccVersion: "2.1.173"
-->

List available resources from configured MCP servers.
Each returned resource will include all standard MCP resource fields plus a 'server' field 
indicating which server the resource belongs to.

Parameters:
- server (optional): The name of a specific MCP server to get resources from. If not provided,
  resources from all servers will be returned.

### listmcpresourcestool

<!--
name: "Tool Description: ListMcpResourcesTool"
description: "Tool description for listing available MCP resources from all configured servers or a specific server"
ccVersion: "2.1.173"
-->

Lists available resources from configured MCP servers.
Each resource object includes a 'server' field indicating which server it's from.

Usage examples:
- List all resources from all servers: `listMcpResources`
- List resources from a specific server: `listMcpResources({ server: "myserver" })`

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
