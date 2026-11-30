---
tool: text_editor_code_execution
harness: claude
source_path: Anthropic/tools/code-execution-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - code-execution-tool
---

# `text_editor_code_execution`

## 1. Description（模型可见描述）

The text_editor tool enables viewing, creating, and modifying text files within the secure sandboxed container environment.

How it works:
- All file operations occur within the sandboxed container filesystem
- User-uploaded files are accessible via INPUT_DIR environment variable

CRITICAL - Environment variable usage in text_editor:  
FOR FILE PATHS (in tool parameters):
- Use '$INPUT_DIR/filename' to access uploaded files (the tool expands $INPUT_DIR)
- NEVER use $OUTPUT_DIR in file paths - this will cause hard failures
- To export files: save to `/tmp`, then use bash_execution with 'cp `/tmp/file` $OUTPUT_DIR/'

FOR FILE CONTENT (code you're writing):
- Treat INPUT_DIR and OUTPUT_DIR as normal environment variables
- Python: os.environ['INPUT_DIR'], os.environ['OUTPUT_DIR']
- Bash scripts: $INPUT_DIR, $OUTPUT_DIR
- These are just strings in your code content, not expanded by the tool

Command guidelines:
- Always use view before editing to understand file structure
- For str_replace commands, ensure search strings are unique and exact
- Include sufficient context in str_replace_based_edit_tool for accurate placement
- Use proper escaping for special characters in search/replace strings

Container environment:
- Shared filesystem with bash_execution and code_execution tools
- Files created or modified are immediately accessible to other tools
- No external network access
- Standard text encodings supported (UTF-8, ASCII, etc.)
- The default choice for paths for new files should be the `/tmp` directory
- Python libraries for PDF manipulation and data processing are pre-installed
- Do not try to install new packages with pip as there is no internet access
- NEVER use 'view' command on directories like $INPUT_DIR, `/tmp`, etc.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string (`view`, `create`, `str_replace`)` | Yes | `-` | The command to execute. Choose from: view, create, or str_replace. |
| `file_text` | `string | null` | No | `-` | Required for create command. The text content to write to the file. |
| `new_str` | `string | null` | No | `-` | Optional for str_replace command. The replacement string. If not provided, old_str will be deleted. |
| `old_str` | `string | null` | No | `-` | Required for str_replace command. The exact string to replace in the file. |
| `path` | `string` | Yes | `-` | The file path to operate on. Do not use on directories. Do not use $OUTPUT_DIR in file path. |
| `view_range` | `array | null` | No | `-` | Optional for view command. Format: [start_line, end_line] where lines are 1-indexed. Use [start_line, -1] to view from start_line to end of file. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "text_editor_code_execution",
  "parameters": {
    "properties": {
      "command": {
        "description": "The command to execute. Choose from: view, create, or str_replace.",
        "enum": [
          "view",
          "create",
          "str_replace"
        ],
        "type": "string"
      },
      "file_text": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "Required for create command. The text content to write to the file."
      },
      "new_str": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "Optional for str_replace command. The replacement string. If not provided, old_str will be deleted."
      },
      "old_str": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "Required for str_replace command. The exact string to replace in the file."
      },
      "path": {
        "description": "The file path to operate on. Do not use on directories. Do not use $OUTPUT_DIR in file path.",
        "type": "string"
      },
      "view_range": {
        "anyOf": [
          {
            "items": {
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          {
            "type": "null"
          }
        ],
        "description": "Optional for view command. Format: [start_line, end_line] where lines are 1-indexed. Use [start_line, -1] to view from start_line to end of file."
      }
    },
    "required": [
      "command",
      "path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
