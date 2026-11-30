---
tool: define_subagent
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `define_subagent`

## 1. Description（模型可见描述）

Define a new subagent type that can then be invoked repeatedly. Subagents always have tools to research the codebase and to communicate with other agents.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Name` | `string` | Yes | `-` | Unique name used to invoke the subagent. |
| `Description` | `string` | Yes | `-` | What this subagent does and when it should be used. |
| `SystemPrompt` | `string` | Yes | `-` | System prompt for the subagent. |
| `EnableWriteTools` | `boolean` | No | `-` | Grant tools to create and edit files, and run commands. |
| `EnableSubagentTools` | `boolean` | No | `-` | Grant tools to define and invoke its own subagents. |
| `EnableMCPTools` | `boolean` | No | `-` | Grant access to MCP tools. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "define_subagent",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "Name": {
        "type": "string",
        "minLength": 1,
        "description": "Unique name used to invoke the subagent."
      },
      "Description": {
        "type": "string",
        "minLength": 1,
        "description": "What this subagent does and when it should be used."
      },
      "SystemPrompt": {
        "type": "string",
        "minLength": 1,
        "description": "System prompt for the subagent."
      },
      "EnableWriteTools": {
        "type": "boolean",
        "description": "Grant tools to create and edit files, and run commands."
      },
      "EnableSubagentTools": {
        "type": "boolean",
        "description": "Grant tools to define and invoke its own subagents."
      },
      "EnableMCPTools": {
        "type": "boolean",
        "description": "Grant access to MCP tools."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "Name",
      "Description",
      "SystemPrompt"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
