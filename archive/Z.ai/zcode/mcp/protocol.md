# ZCode MCP Protocol & Subagent Server Scoping

- Workspace MCP server configs live in host config; subagents reference named servers or sanitized inline configs (`parseAgentMcpServers`).
- Inline definitions from Agent docs cannot forge `source` or `official` fields to bypass workspace trust.
- Model-visible MCP names follow sanitized `mcp__<server>__<tool>` conventions.

Evidence: `apps/zcode-cli/packages/core/src/subagent/mcp-config.ts`
