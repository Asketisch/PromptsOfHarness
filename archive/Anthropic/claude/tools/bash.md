---
tool: bash
harness: claude
source_path: Anthropic/tools/bash-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
---

# `bash`

## 1. Description（模型可见描述）

Run commands in a bash shell
* When invoking this tool, the contents of the "command" parameter does NOT need to be XML-escaped.
* You have access to a mirror of common linux and python packages via apt and pip.
* State is persistent across command calls and discussions with the user.
* To inspect a particular line range of a file, e.g. lines 10-25, try 'sed -n 10,25p /path/to/the/file'.
* Please avoid commands that may produce a very large amount of output.
* Please run long lived commands in the background, e.g. 'sleep 10 &' or start a server in the background.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | No | `-` | The bash command to run. Required unless the tool is being restarted. |
| `restart` | `boolean` | No | `-` | Specifying true will restart this tool. Otherwise, leave this unspecified. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "bash",
  "parameters": {
    "properties": {
      "command": {
        "description": "The bash command to run. Required unless the tool is being restarted.",
        "type": "string"
      },
      "restart": {
        "description": "Specifying true will restart this tool. Otherwise, leave this unspecified.",
        "type": "boolean"
      }
    },
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
