---
tool: mcp
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-mcp-connector-sign-in-recheck.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `mcp`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: MCP connector sign-in recheck"
description: "Describes the stub tool that retries an installed MCP connector whose sign-in stopped working, how to react to success or failure, and not to ask the user for codes, tokens or URLs"
ccVersion: "2.1.309"
variables:
  - "MCP_CONNECTOR_DISPLAY_NAME"
-->
The "${MCP_CONNECTOR_DISPLAY_NAME}" connector is installed, but its sign-in has stopped working, so its tools are unavailable. Call this tool only when the user's request needs this connector (even if they didn't name it explicitly). It tries the connection again. If the connector still needs a sign-in, the call fails, and the user may be shown a prompt to sign in again. Then tell them in one short sentence that ${MCP_CONNECTOR_DISPLAY_NAME} needs them to sign in again, carry on with whatever does not need it, and do not call this tool again until they send another message. If the call fails for another reason, tell them that ${MCP_CONNECTOR_DISPLAY_NAME} is not available right now. If the connection succeeds, the connector's tools become available. Do not ask the user for authorization codes, tokens, or URLs.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
