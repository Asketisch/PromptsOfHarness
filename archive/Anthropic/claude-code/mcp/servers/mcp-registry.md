# MCP Server: `mcp-registry`

#### `mcp__mcp-registry__list_connectors`

Render the user's installed connectors as an interactive card. Call this when the user asks what connectors they have; pass keywords to filter. To suggest a connector for the user to add, use suggest_connectors instead.

```yaml
{
  "type": "object",
  "properties": {
    "keywords": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Optional keywords to filter installed connectors by name/description"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__mcp-registry__search_mcp_registry`

Search for available connectors in the MCP registry. Call this when connecting to a new MCP might help resolve the user query.

Examples:
- "check my Asana tasks" → search ["asana", "tasks", "todo"]
- "find issues in Jira" → search ["jira", "issues"]
- "help me manage my tasks" → search ["tasks", "todo", "project management"]
- "did the call cover Mike's latest ticket" → thinking: "I don't have any context about the call or meeting, let's see if there are any connectors available" → search ["meeting", "gong", "meet", "zoom"]

Returns results with connected status. Call suggest_connectors to show unconnected ones to the user.

```yaml
{
  "type": "object",
  "properties": {
    "keywords": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Search keywords in English extracted from user's request (e.g., ['asana', 'tasks', 'todo'] for task-related requests)"
    }
  },
  "required": [
    "keywords"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__mcp-registry__suggest_connectors`

Display connector suggestions to the user with Connect buttons. Call this:
- After search_mcp_registry when it returned connectors that are not yet connected or whose tools are disabled in chat, and would help with the user's task
- When a tool call fails with an authentication or credential error — pass the server UUID from the failed tool name (format: mcp__{uuid}__{toolName}) so the user can re-authenticate

Do NOT call this if:
- The connector is already connected and working (just use it directly)
- None of the search results are relevant to what the user needs

```yaml
{
  "type": "object",
  "properties": {
    "uuids": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "UUIDs of connectors to suggest. Either the directoryUuid from search results, or for reconnecting a failed tool, extract the server UUID from the tool name — tool names follow the format mcp__{uuid}__{toolName}, pass just the UUID portion"
    },
    "keywords": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Single lowercase noun for what the user is working with. Keep it generic — strip product/brand names: ['calendar'] not ['google calendar'], ['issues'] not ['linear'], ['messages'] not ['slack messages']. Renders in the UI as 'For your {keyword}', so it must read naturally after 'For your'."
    }
  },
  "required": [
    "uuids"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__mcp-registry__list_connectors`

Render the user's installed connectors as an interactive card. Call this when the user asks what connectors they have; pass keywords to filter. To suggest a connector for the user to add, use suggest_connectors instead.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "properties": {
    "keywords": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "type": "object"
}
```

#### `mcp__mcp-registry__search_mcp_registry`

Search for available connectors in the MCP registry. Call this when connecting to a new MCP might help resolve the user query.

Examples:
- "check my Asana tasks" → search ["asana", "tasks", "todo"]
- "find issues in Jira" → search ["jira", "issues"]
- "help me manage my tasks" → search ["tasks", "todo", "project management"]
- "did the call cover Mike's latest ticket" → thinking: "I don't have any context about the call or meeting, let's see if there are any connectors available" → search ["meeting", "gong", "meet", "zoom"]

Returns results with connected status. Call suggest_connectors to show unconnected ones to the user.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "properties": {
    "keywords": {
      "description": "Search keywords in English extracted from user's request (e.g., ['asana', 'tasks', 'todo'] for task-related requests)",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "keywords"
  ],
  "type": "object"
}
```

#### `mcp__mcp-registry__suggest_connectors`

Display connector suggestions to the user with Connect buttons. Call this:
- After search_mcp_registry when it returned connectors that are not yet connected or whose tools are disabled in chat, and would help with the user's task
- When a tool call fails with an authentication or credential error — pass the server UUID from the failed tool name (format: mcp__{uuid}__{toolName}) so the user can re-authenticate

Do NOT call this if:
- The connector is already connected and working (just use it directly)
- None of the search results are relevant to what the user needs

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "properties": {
    "keywords": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "uuids": {
      "description": "UUIDs of connectors to suggest. Either the directoryUuid from search results, or for reconnecting a failed tool, extract the server UUID from the tool name — tool names follow the format mcp__{uuid}__{toolName}, pass just the UUID portion",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "uuids"
  ],
  "type": "object"
}
```
