# MiniMax MCP Progressive Disclosure & `mcp_invoke`

- Turn MCP tools originate as `builtin-matrix`, `builtin`, or `configured` (`listMcpRuntimeToolEntriesForTurn`).
- Only `configured` tools are eligible for progressive-disclosure deferral; deferred tools remain callable via `mcp_invoke`.

Evidence: `packages/local-runtime-v2/src/service/mcp/tools/runtime-tools.ts`
