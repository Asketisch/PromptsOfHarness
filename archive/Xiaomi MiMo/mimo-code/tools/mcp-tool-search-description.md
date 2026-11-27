Fetches full schema definitions for deferred MCP tools so they can be called.

Deferred tools are announced by name in <system-reminder> blocks attached to user messages. Until fetched, only the name is known — there is no parameter schema. This tool takes a query, matches it against the deferred tool list, and returns the matched tools' complete JSONSchema definitions inside a <functions> block. Deferred tools are never added to the tool list: call one through ${MCP_TOOL_USE_ID} with its name and arguments matching the fetched schema.

Query forms:
- "select:tool_a,tool_b" — fetch these exact tools by name
- "slack send message" — keyword search, up to max_results best matches
- "+slack send" — require "slack" in the name, rank by remaining terms

This tool is not available inside exec; exec scripts discover their request-authorized MCP tools through the global ALL_TOOLS catalog and call them through tools.