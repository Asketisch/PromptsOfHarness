---
tool: readmcpresourcedirtool
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-readmcpresourcedirtool-prompt.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `readmcpresourcedirtool`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: ReadMcpResourceDirTool prompt"
description: "Tool prompt for listing direct children of an MCP directory resource and explaining the required server and uri parameters"
ccVersion: "2.1.186"
variables:
  - "DIRECTORY_MIME_TYPE"
-->

List the direct children of a directory resource on an MCP server (`resources/directory/read`).

Parameters:
- server (required): The name of the MCP server to read from
- uri (required): The URI of the directory resource

The listing is not recursive. Each entry carries its own `uri`; subdirectories appear with mimeType "${DIRECTORY_MIME_TYPE}" — call this tool again on a subdirectory's `uri` to descend.

Only usable against a server that has declared support for directory listing; other servers return an error.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
