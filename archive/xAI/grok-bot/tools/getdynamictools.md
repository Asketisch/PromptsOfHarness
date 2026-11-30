---
tool: GetDynamicTools
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `GetDynamicTools`

## 1. Description（模型可见描述）

**Description:**

Discover and inspect tools available through dynamic namespaces, e.g. MCP servers.

1. {"namespace":"`<id>`"}: returns full input schemas and full descriptions for every tool in that namespace.
2. {"namespace":"`<id>`","toolName":"`<name>`"}: returns the full schema and full description for one tool.
3. {"pattern":"`<regex>`"}: searches namespace and tool names across all namespaces using RE2 syntax.
4. {"namespace":"`<id>`","pattern":"`<regex>`"}: searches tool names within that namespace.
5. No arguments: returns the full catalog. Prefer a namespace or pattern when possible.

Pattern-search and catalog results shorten long descriptions to 200 characters, ending with "... [truncated]". Namespace and single-tool lookups always return the complete description, so fetch the tool directly when you need the full text.  
The response includes namespaceStatus for MCP-backed namespaces; do not treat namespaces in "needsAuth", "needsGrant", "error", or "loading" states as usable.  
Always call this tool to discover a tool's schema before calling it with CallDynamicTool.

MCP authentication: a namespace whose namespaceStatus is "needsAuth" or "needsGrant" stays unusable until the user connects it or grants you access. Call AuthenticateMcpServer on it instead of refetching this descriptor; it is already installed, so never propose installing it.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `namespace` | `string` | No | `-` | Dynamic namespace to inspect, e.g. an MCP server. |
| `pattern` | `string` | No | `-` | RE2 regex pattern to search namespace and tool names (max 256 chars). Optionally combine with namespace to scope the search. |
| `toolName` | `string` | No | `-` | Tool name within the namespace. Requires namespace to be set. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "namespace": {
      "description": "Dynamic namespace to inspect, e.g. an MCP server.",
      "type": "string"
    },
    "pattern": {
      "description": "RE2 regex pattern to search namespace and tool names (max 256 chars). Optionally combine with namespace to scope the search.",
      "type": "string"
    },
    "toolName": {
      "description": "Tool name within the namespace. Requires namespace to be set.",
      "type": "string"
    }
  },
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
