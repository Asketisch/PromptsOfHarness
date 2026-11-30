# MCP Server: `ccd_connectors`

#### `mcp__ccd_connectors__reconnect_session_connector`

Re-dial a connector of this session whose status is "failed" (session_connectors_status, kind "connector"), like the Reconnect button in this session's MCP servers (/mcp). Other MCP servers (kind "server") are the user's to reconnect. The reconnect runs when your current turn ends; if it succeeds the server's tools are available from your next turn, so end the turn and check session_connectors_status afterwards. A server whose status is "needs_auth" cannot be fixed this way; the user signs it in (the result says where).

```yaml
{
  "type": "object",
  "properties": {
    "server": {
      "description": "The server's name (or a connector's id) as listed by session_connectors_status.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_connectors__session_connectors_status`

List the MCP servers ("connectors") available to THIS session and their state: the user's claude.ai connectors (kind "connector", enabled for this session or not), plugin-provided servers, project .mcp.json and user-config servers, and desktop extensions. Each row has status connected | needs_auth | failed | pending | disabled and a tool_count when connected.

Use this to answer "which connectors does this session have", to check on a connector after enabling or reconnecting it, or when a tool you expected is missing. A "needs_auth" server can only be signed in by the user: tell them to type /mcp in this session to open its MCP servers, and sign in there (or in Connectors); in an SSH session, to sign in with /mcp in a terminal on the computer running the session. To find connectors the user has not installed at all, use the mcp-registry tools (search_mcp_registry / suggest_connectors) instead.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_connectors__set_session_connector_enabled`

Turn one of the user's claude.ai connectors on or off for this session: the same switch as the Connectors submenu of the composer's + menu, and it also becomes the default for new sessions. Pass the connector's name or id from session_connectors_status (kind "connector" rows only; plugin, project and desktop servers are managed from their own settings).

The change is applied when your current turn ends: an enabled connector's tools are available from your NEXT turn, so finish the turn by telling the user what you enabled and what you'll do with it. Only call this when the user's request needs that connector (or they asked to turn it off). In default mode the user approves each call; in auto mode the auto-mode classifier decides.

```yaml
{
  "type": "object",
  "properties": {
    "connector": {
      "description": "The connector's name or id, as listed by session_connectors_status (kind "connector").",
      "type": "string"
    },
    "enabled": {
      "description": "true to turn it on for this session, false to turn it off.",
      "type": "boolean"
    },
    "connector_id": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    },
    "_consent": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_connectors__reconnect_session_connector`

Re-dial a connector of this session whose status is "failed" (session_connectors_status, kind "connector"), like the Reconnect button in this session's MCP servers (/mcp). A plugin's server can be re-dialed too. Other MCP servers are the user's to reconnect. The reconnect runs when your current turn ends; if it succeeds the server's tools are available from your next turn, so end the turn and check session_connectors_status afterwards. A server whose status is "needs_auth" cannot be fixed this way; the user signs it in (the result says where).

```yaml
{
  "type": "object",
  "properties": {
    "server": {
      "description": "The server's name (or a connector's id) as listed by session_connectors_status.",
      "type": "string"
    }
  },
  "required": [
    "server"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_connectors__session_connectors_status`

List the MCP servers ("connectors") available to THIS session and their state: the user's claude.ai connectors (kind "connector", enabled for this session or not), plugin-provided servers, project .mcp.json and user-config servers, and desktop extensions. Each row has status connected | needs_auth | failed | pending | disabled and a tool_count when connected.

Use this to answer "which connectors does this session have", to check on a connector after enabling or reconnecting it, or when a tool you expected is missing. A "needs_auth" server can only be signed in by the user: tell them to type /mcp in this session to open its MCP servers, and sign in there (or in Connectors); in an SSH or WSL session, to sign in with /mcp in a terminal on the computer running the session, and then to press Reconnect in the session's MCP servers (/mcp) or, where /mcp opens no such dialog, to start a new session. To find connectors the user has not installed at all, use the mcp-registry tools (search_mcp_registry / suggest_connectors) instead.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_connectors__set_session_connector_enabled`

Turn one of the user's claude.ai connectors on or off for this session: the same switch as the Connectors submenu of the composer's + menu, and it also becomes the default for new sessions. Pass the connector's name or id from session_connectors_status (kind "connector" rows only; plugin, project and desktop servers are managed from their own settings).

The change is applied when your current turn ends: an enabled connector's tools are available from your NEXT turn, so finish the turn by telling the user what you enabled and what you'll do with it. Only call this when the user's request needs that connector (or they asked to turn it off). In default mode the user approves each call; in auto mode the auto-mode classifier decides.

```yaml
{
  "type": "object",
  "properties": {
    "connector": {
      "description": "The connector's name or id, as listed by session_connectors_status (kind "connector").",
      "type": "string"
    },
    "enabled": {
      "description": "true to turn it on for this session, false to turn it off.",
      "type": "boolean"
    },
    "connector_id": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    },
    "_consent": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    }
  },
  "required": [
    "connector",
    "enabled"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
