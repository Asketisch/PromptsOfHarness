---
tool: AddMcpServer
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `AddMcpServer`

## 1. Description（模型可见描述）

**Description:**

Add an MCP server that isn't in the catalog to the user's Cursor account. Before adding a server by URL, run SearchPlugins for it: when the catalog has a plugin for the same service, install that plugin with InstallPlugin instead, because a plugin signs in as the user while a keyless custom server can share the provider's anonymous rate limit with every other user. Use this when the user gives you a link or a launch command for a server that SearchPlugins doesn't know. Only call this after the user agrees to add it. Confirm with a question widget first, since it changes the user's account configuration and the server can run commands or reach external services on their behalf. Provide EITHER a remote `url` OR a local `command` with `args` (and `env` for secrets), not both. For a remote server's credentials, use `headers` for static bearer/API-key auth, or `auth` for an OAuth provider that publishes a pre-registered client ID (its `CLIENT_ID`, optional `CLIENT_SECRET`, and `scopes`) instead of supporting dynamic client registration. A remote server runs on the backend; a `command` server runs on your computer, which has node, npm, bun, python3, and uv, so `npx -y <pkg>` and `uvx <pkg>` both work. Install anything else it needs with Shell first. That command also runs in this user's other agents, so say so when you confirm. Ask the user for the exact endpoint or command and any secrets rather than guessing; if you only have a link, open it first (WebFetch) to find the connection details. Newly added tools become available to you on your next message.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `args` | `string` | No | `-` | Arguments for the stdio command, e.g. ["-y", "@acme/mcp-server"]. |
| `auth` | `string` | No | `-` | Optional OAuth client settings for a remote server whose provider does not support dynamic client registration and instead publishes a pre-registered client ID. Use `headers` for static bearer/API-key auth; use `auth` only for OAuth. Remote servers only. Never combine with `command`. |
| `command` | `string` | No | `-` | For a local (stdio) server: the executable to run on Grok Bot's computer, e.g. "npx". Provide command OR url, not both. |
| `env` | `object` | No | `-` | Environment variables for the stdio command, e.g. { "API_KEY": "<token>" }. Ask the user for any secret rather than guessing. |
| `headers` | `object` | No | `-` | Optional HTTP headers for a remote server with static bearer/API-key auth, e.g. { "Authorization": "Bearer <token>" }. Ask the user for any secret rather than guessing. |
| `name` | `string` | No | `-` | A short, unique name for the server, e.g. "superpowers". |
| `url` | `string` | No | `-` | For a remote server: its MCP endpoint URL (https). Provide url OR command, not both. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "args": {
      "description": "Arguments for the stdio command, e.g. ["-y", "@acme/mcp-server"].",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "auth": {
      "description": "Optional OAuth client settings for a remote server whose provider does not support dynamic client registration and instead publishes a pre-registered client ID. Use `headers` for static bearer/API-key auth; use `auth` only for OAuth. Remote servers only. Never combine with `command`.",
      "properties": {
        "CLIENT_ID": {
          "description": "The OAuth client ID the server publishes for pre-registered clients.",
          "minLength": 1,
          "type": "string"
        },
        "CLIENT_SECRET": {
          "description": "Optional OAuth client secret. Ask the user for it rather than guessing; many public clients need none.",
          "type": "string"
        },
        "scopes": {
          "description": "Optional OAuth scopes to request, e.g. ["tweet.read", "offline.access"].",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "CLIENT_ID"
      ],
      "type": "object"
    },
    "command": {
      "description": "For a local (stdio) server: the executable to run on Grok Bot's computer, e.g. "npx". Provide command OR url, not both.",
      "minLength": 1,
      "type": "string"
    },
    "env": {
      "description": "Environment variables for the stdio command, e.g. { "API_KEY": "<token>" }. Ask the user for any secret rather than guessing.",
      "type": "object"
    },
    "headers": {
      "description": "Optional HTTP headers for a remote server with static bearer/API-key auth, e.g. { "Authorization": "Bearer <token>" }. Ask the user for any secret rather than guessing.",
      "type": "object"
    },
    "name": {
      "description": "A short, unique name for the server, e.g. "superpowers".",
      "minLength": 1,
      "type": "string"
    },
    "url": {
      "description": "For a remote server: its MCP endpoint URL (https). Provide url OR command, not both.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
