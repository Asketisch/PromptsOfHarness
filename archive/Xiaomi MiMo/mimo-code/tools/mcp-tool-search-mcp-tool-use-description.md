Calls a deferred MCP tool by name.

Deferred MCP tools are announced in <system-reminder> blocks and are not in the tool list. Fetch a tool's schema with ${MCP_TOOL_SEARCH_ID}, then call it here: `name` is the exact tool name and `arguments` is an object matching that tool's parameters schema. The result is the MCP tool's own result.

If the arguments are rejected, the error includes the tool's schema; fix the arguments and retry. This tool is not available inside exec.