# Gemini CLI MCP Tools, Prompts & Resources

- Discovered MCP tools attach via `mcp-tool.ts` (`DiscoveredMCPTool`).
- MCP Prompts discovered by server via `getMCPServerPrompts(config, serverName)` (`mcp-prompts.ts`).
- MCP Resources exposed to the model via `list_mcp_resources` and `read_mcp_resource`.

Evidence: `packages/core/src/prompts/mcp-prompts.ts`
