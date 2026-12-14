# MCP Server: `plugin_claude-platform_docs`

#### `mcp__plugin_claude-platform_docs__get_api_endpoint`

Get detailed information about a specific API endpoint including parameters, request body, and responses.

```yaml
{
  "type": "object",
  "properties": {
    "method": {
      "type": "string",
      "enum": [
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE"
      ],
      "description": "HTTP method"
    },
    "path": {
      "type": "string",
      "description": "API path (e.g., /v1/messages)"
    },
    "sdk_language": {
      "description": "Language of the endpoint's types and code example. Default: http (a cURL example).",
      "type": "string",
      "enum": [
        "http",
        "cli",
        "typescript",
        "python",
        "java",
        "go",
        "ruby",
        "csharp",
        "php"
      ]
    },
    "platform": {
      "description": "Cloud platform whose version of the endpoint to get. Default: claude_api, Claude Platform's own version.",
      "type": "string",
      "enum": [
        "claude_api",
        "aws_bedrock"
      ]
    }
  },
  "required": [
    "method",
    "path"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__plugin_claude-platform_docs__get_doc`

Get the full content of a documentation page. Returns the page title, description, URL, and cleaned markdown content.

```yaml
{
  "type": "object",
  "properties": {
    "path": {
      "type": "string",
      "maxLength": 2048,
      "description": "Documentation path (e.g., /docs/en/home or home) or a result URL from search_docs (e.g., https://platform.claude.com/docs/en/home). For fuzzy lookup, use search_docs."
    },
    "sdk_languages": {
      "description": "Only include code examples in these languages. Without it, pages include the examples in every language and are much longer.",
      "type": "array",
      "items": {
        "type": "string",
        "enum": [
          "typescript",
          "javascript",
          "boto3",
          "python",
          "java",
          "kotlin",
          "swift",
          "ruby",
          "go",
          "cli",
          "bash",
          "curl",
          "php",
          "csharp",
          "http",
          "terraform",
          "node",
          "shell",
          "c#"
        ]
      }
    }
  },
  "required": [
    "path"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__plugin_claude-platform_docs__get_navigation`

Get the documentation navigation: tabs, groups of pages, and pages with their paths. Call it without arguments to see every tab and its groups, then pass `tab` and `group_path` to see the pages of a group. A group marked "(not expanded)" in the markdown, or without pages and groups in the structured result, has pages or subgroups that the result leaves out.

```yaml
{
  "type": "object",
  "properties": {
    "tab": {
      "description": "Start at this tab, by label or slug, including a sub-tab of a dropdown (e.g., messages, api-reference). Without it, the result covers every tab.",
      "type": "string"
    },
    "group_path": {
      "description": "Start at this group inside `tab`: the labels of the nested groups, outermost first (e.g., ["Context management"]). Needs `tab`.",
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "depth": {
      "description": "How many levels of groups below the start to include (default: 1). Groups at the last level come without their pages or subgroups; add their labels to `group_path` to see them. Each extra level makes the result larger.",
      "type": "integer",
      "minimum": 1,
      "maximum": 9007199254740991
    },
    "format": {
      "description": "Format of the text result (default: markdown). The structured result is always JSON.",
      "type": "string",
      "enum": [
        "json",
        "markdown"
      ]
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__plugin_claude-platform_docs__search_docs`

Search Claude documentation (the guides and the API reference together) by keyword. Put a phrase in double quotes to match it exactly (case is ignored). Returns matching pages and API endpoints ranked by relevance, with snippets showing context around matches.

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Search query: keywords. Double quotes mark an exact phrase, which a result must contain. Example: "extended thinking" budget"
    },
    "limit": {
      "description": "Maximum results to return (default: 10, max: 50)",
      "type": "number"
    },
    "sdk_language": {
      "description": "Search this SDK's API reference together with the guides. Accepts an SDK language such as "python" or "typescript", or "http" (default — the language-neutral REST reference); unrecognized values fall back to "http". Results for endpoints then link to that SDK's reference pages and match its method names.",
      "type": "string"
    },
    "kind": {
      "description": "Only return results of one kind: "prose_page" (guide pages), "api_sdk_method" (one API method, such as "Create a Message"), or "api_sdk_resource" (a group of endpoints, such as Messages).",
      "type": "string",
      "enum": [
        "prose_page",
        "api_sdk_method",
        "api_sdk_resource"
      ]
    }
  },
  "required": [
    "query"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
