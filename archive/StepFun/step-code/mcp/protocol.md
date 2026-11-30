# Step Code MCP Environment & Credential Resolution

- Matches MCP SDK `DEFAULT_INHERITED_ENV_VARS` allowlist instead of leaking arbitrary host process environment variables.
- Supplies `STEPFUN_API_KEY` automatically from stored OAuth/API credentials if unset.

Evidence: `packages/coding-agent/src/step/mcp-environment.ts`
