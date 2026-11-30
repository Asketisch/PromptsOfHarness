---
tool: refreshmcptools
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-refreshmcptools-prompt.md
evidence_paths:
  - system-prompts/tool-description-refreshmcptools-prompt.md
  - system-prompts/tool-description-refreshmcptools.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `refreshmcptools`

## 1. Description（模型可见描述）

### refreshmcptools-prompt

<!--
name: "Tool Description: RefreshMcpTools prompt"
description: "Tool prompt for refreshing one or all connected MCP servers tool lists and interpreting per-server results"
ccVersion: "2.1.211"
-->
Re-query the tool lists of connected MCP servers and update the available tools.

Returns one entry per server: the server name, refresh status, current tool count, and which tool names were added or removed relative to what was previously available. Servers that are not currently connected are reported as not_connected (this tool never dials or re-dials connections — it only re-reads the tool list over the existing connection).

Parameters:
- server (optional): The name of a specific MCP server to refresh. If not provided, all connected servers are refreshed.

### refreshmcptools

<!--
name: "Tool Description: RefreshMcpTools"
description: "Describes when and how to refresh connected MCP servers tool lists to recover missing or stale tools"
ccVersion: "2.1.248"
variables:
  - "REFRESHED_TOOLS_ACCESS_NOTE_FN"
-->
Re-queries the tool list of connected MCP servers and updates the set of available tools, reporting which tools were added or removed.

MCP servers normally push a notification when their tool list changes, but that notification can be missed (connection hiccups, a device announcing while the notification stream was down). Use this tool to re-sync when the available tools may be out of date. Good triggers:
- The user says a device or app is now open or connected (e.g. "my desktop IS open", "I just started the app") after a tool call failed with device-not-connected or the expected tools are missing.
- A tool you expect an MCP server to provide is absent from your available tools.
- A server's tools look stale after its connection recovered.

${REFRESHED_TOOLS_ACCESS_NOTE_FN()}

Usage:
- Refresh all connected servers: `RefreshMcpTools` with no arguments
- Refresh one server: `RefreshMcpTools({ server: "myserver" })`

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
