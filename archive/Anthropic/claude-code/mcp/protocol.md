# Claude Code MCP & Tool Invocation Protocol

## Tool Calling Syntax & Deferred Loading

# Tools

In this environment you have access to a set of tools you can use to answer the user's question.  
You can invoke functions by writing a "`<antml:invoke>`" block like the following as part of your reply to the user:

`<antml:invoke name="$FUNCTION_NAME">`

`<antml:parameter name="$PARAMETER_NAME">$PARAMETER_VALUE</antml:parameter>` 

...

`</antml:invoke>`

`<antml:invoke name="$FUNCTION_NAME2">`

...

`</antml:invoke>`

String and scalar parameters should be specified as is, while lists and objects should use JSON format.

Here are the functions available in JSONSchema format:

## Observed Built-in / Connector MCP Servers

- `12ea40f2-0de3-482b-a4be-f8e547b89e17` (`mcp/servers/12ea40f2-0de3-482b-a4be-f8e547b89e17.md`)
- `1a59c906-04da-521d-bda7-7f71b9f9e01c` (`mcp/servers/1a59c906-04da-521d-bda7-7f71b9f9e01c.md`)
- `1password` (`mcp/servers/1password.md`)
- `6f616b42-0ed8-571e-823f-ee4aca6b7ce9` (`mcp/servers/6f616b42-0ed8-571e-823f-ee4aca6b7ce9.md`)
- `92f4d9b7-b95c-4d39-9acc-8aa95edbf539` (`mcp/servers/92f4d9b7-b95c-4d39-9acc-8aa95edbf539.md`)
- `Claude_Browser` (`mcp/servers/claude_browser.md`)
- `Claude_Code_Remote` (`mcp/servers/claude_code_remote.md`)
- `Claude_Code_iOS_Simulator` (`mcp/servers/claude_code_ios_simulator.md`)
- `Claude_Docs` (`mcp/servers/claude_docs.md`)
- `Gmail` (`mcp/servers/gmail.md`)
- `Google_Calendar` (`mcp/servers/google_calendar.md`)
- `Google_Drive` (`mcp/servers/google_drive.md`)
- `be40d670-1c67-4171-bc73-ed118a70f0bd` (`mcp/servers/be40d670-1c67-4171-bc73-ed118a70f0bd.md`)
- `ccd_connectors` (`mcp/servers/ccd_connectors.md`)
- `ccd_directory` (`mcp/servers/ccd_directory.md`)
- `ccd_host` (`mcp/servers/ccd_host.md`)
- `ccd_pr` (`mcp/servers/ccd_pr.md`)
- `ccd_session` (`mcp/servers/ccd_session.md`)
- `ccd_session_mgmt` (`mcp/servers/ccd_session_mgmt.md`)
- `ccd_settings` (`mcp/servers/ccd_settings.md`)
- `ccd_sidebar` (`mcp/servers/ccd_sidebar.md`)
- `ccd_turn` (`mcp/servers/ccd_turn.md`)
- `ccd_view` (`mcp/servers/ccd_view.md`)
- `ccd_window` (`mcp/servers/ccd_window.md`)
- `claude-code-remote` (`mcp/servers/claude-code-remote.md`)
- `claude-in-chrome` (`mcp/servers/claude-in-chrome.md`)
- `claude.ai Claude Docs` (`mcp/servers/claude.ai-claude-docs.md`)
- `claude_ai_Claude_Docs` (`mcp/servers/claude_ai_claude_docs.md`)
- `claude_ai_Gmail` (`mcp/servers/claude_ai_gmail.md`)
- `claude_ai_Google_Calendar` (`mcp/servers/claude_ai_google_calendar.md`)
- `claude_ai_Google_Drive` (`mcp/servers/claude_ai_google_drive.md`)
- `claude_ai_Microsoft_365` (`mcp/servers/claude_ai_microsoft_365.md`)
- `computer-use` (`mcp/servers/computer-use.md`)
- `easel` (`mcp/servers/easel.md`)
- `github` (`mcp/servers/github.md`)
- `mcp-registry` (`mcp/servers/mcp-registry.md`)
- `plugin:claude-platform:docs` (`mcp/servers/plugin-claude-platform-docs.md`)
- `plugin_claude-platform_docs` (`mcp/servers/plugin_claude-platform_docs.md`)
- `scheduled-tasks` (`mcp/servers/scheduled-tasks.md`)
- `terminal` (`mcp/servers/terminal.md`)
- `visualize` (`mcp/servers/visualize.md`)
