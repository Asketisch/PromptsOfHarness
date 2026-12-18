# Mistral Vibe MCP Protocol & Tool Naming

- MCP servers are declared in the host config as `MCPServer` (stdio / http / streamable-http) with optional `MCPOAuth`; each entry carries a `name` alias, an optional `prompt` usage hint, and a `disabled` / `disabled_tools` filter.
- `MCPRegistry` resolves authorization, caches the raw remote descriptors (`LegacyMCPDescriptorCache`) and builds one proxy tool class per remote tool.
- Legacy path: the published name is `<alias>_<remote_tool>` and the description is `[<alias>] ` + the remote description + `\nHint: <server prompt>`.
- Unified Harness path: `mcp_tool_config_name(server_name, remote_name)` yields `<server>_<remote>`; the server `prompt` becomes the whole tool-group description.
- There is no MCP system-prompt fragment. The only MCP mention in the product prompt is the instruction-hierarchy line `Skills / MCP output`, which ranks MCP output below user messages and AGENTS.md.
- `ToolManager._integrate_mcp_async` merges the discovered tools into the session tool set; `suspend_mcp` withdraws a source or a single remote tool.

Evidence: `vibe/core/tools/mcp/registry.py`, `harness/runtimes/python/python/mistralai_vibe_local_harness/vibe/_mcp_naming.py`
