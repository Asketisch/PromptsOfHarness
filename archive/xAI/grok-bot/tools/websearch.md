---
tool: WebSearch
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `WebSearch`

## 1. Description（模型可见描述）

**Description:**

Search the web for real-time information about any topic. Returns summarized information from search results and relevant URLs.

Use this tool when you need up-to-date information that might not be available or correct in your training data, or when you need to verify current facts.  
This includes queries about:
- Libraries, frameworks, and tools whose APIs, best practices, or usage instructions are frequently updated. ("How do I run Postgres in a container?")
- Current events or technology news. ("Which AI model is best for coding?")
- Informational queries similar to what you might Google ("kubernetes operator for mysql")

IMPORTANT - Use the correct year in search queries:
- Today's date is 2026-07-10. You MUST use this year when searching for recent information, documentation, or current events.
- Example: If today is 2026-07-10 and the user asks for "latest React docs", search for "React documentation 2026", NOT "React documentation 2025"

Results come from an external search index that some sites block, so a missing or stale result is not evidence a page or fact does not exist. When search comes up empty for something that should exist, try WebFetch on a likely URL, then fall back to a browser subagent when one is available, or `curl` via Shell.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `explanation` | `string` | No | `-` | One sentence explanation as to why this tool is being used, and how it contributes to the goal. |
| `search_term` | `string` | Yes | `-` | The search term to look up on the web. Be specific and include relevant keywords for better results. For technical queries, include version numbers or dates if relevant. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "explanation": {
      "description": "One sentence explanation as to why this tool is being used, and how it contributes to the goal.",
      "type": "string"
    },
    "search_term": {
      "description": "The search term to look up on the web. Be specific and include relevant keywords for better results. For technical queries, include version numbers or dates if relevant.",
      "type": "string"
    }
  },
  "required": [
    "search_term"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
