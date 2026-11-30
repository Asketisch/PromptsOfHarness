---
tool: search_marketplace
harness: antigravity
source_path: Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-ide
---

# `search_marketplace`

## 1. Description（模型可见描述）

Searches the Agent Marketplace catalog for plugins and skills by keyword, returning matches in relevance order with their id, name, kind, description, and install status. Use when the user asks to browse, find, or install plugins or skills, or proactively whenever the task involves a product, service, or workflow that no installed tool, MCP server, or skill covers — check here before improvising a workaround or saying you cannot do it.

Guidelines:
- Suggest 1 strong match (at most 2 if substantially different, or up to 3 when browsing) with a one-sentence reason and `<plugin-card catalog-id="<id>"></plugin-card>` on its own line. Tell the user they can add it from the card; never install it yourself.
- If the entry is needed for the core task or would replace a fragile workaround, suggest it upfront and stop so the user can add it from the card and let you continue with it or ask you to use a workaround instead. If you can already complete the task cleanly with existing tools, do that first and put the suggestion at the end of your reply.
- Never emit a `<plugin-card>` for installed entries — tell the user it is already installed (and to enable it if disabled). The one exception: when a tool error asks you to show a `<plugin-card>` so the user can sign in to a plugin.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `queries` | `string` | Yes | `-` | One to three short keyword variants in a single call: the product name, its common abbreviation, and the capability (e.g. ["google calendar", "gcal", "calendar"]); queries beyond the third are ignored. Each is matched case-insensitively as a substring of entry names and descriptions, so prefer single words or short phrases over sentences. |
| `kind` | `string (`plugin`, `skill`, `all`)` | No | `-` | Which kind of entry to return. Defaults to plugin. |
| `limit` | `integer` | No | `-` | Maximum number of results to return. Defaults to 5, at most 15. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "search_marketplace",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "queries": {
        "items": {
          "type": "string"
        },
        "type": "array",
        "minItems": 1,
        "description": "One to three short keyword variants in a single call: the product name, its common abbreviation, and the capability (e.g. ["google calendar", "gcal", "calendar"]); queries beyond the third are ignored. Each is matched case-insensitively as a substring of entry names and descriptions, so prefer single words or short phrases over sentences."
      },
      "kind": {
        "type": "string",
        "enum": [
          "plugin",
          "skill",
          "all"
        ],
        "description": "Which kind of entry to return. Defaults to plugin."
      },
      "limit": {
        "type": "integer",
        "description": "Maximum number of results to return. Defaults to 5, at most 15."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "queries"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
