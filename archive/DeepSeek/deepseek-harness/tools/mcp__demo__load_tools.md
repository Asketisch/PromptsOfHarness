---
tool: mcp__demo__load_tools
harness: deepseek-harness
source_path: snapshots/session/mcp-tool-loading/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `mcp__demo__load_tools`

## 1. Description（模型可见描述）

Add tools from MCP server demo to your tool list. The system prompt lists them under "On-demand tools from MCP server demo".

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tools` | `array` | Yes | `-` | Tool names exactly as that list shows them. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "tools": {
      "type": "array",
      "description": "Tool names exactly as that list shows them.",
      "items": {
        "type": "string"
      }
    }
  },
  "required": [
    "tools"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/mcp-tool-loading/tool-schemas.expected.json`.
