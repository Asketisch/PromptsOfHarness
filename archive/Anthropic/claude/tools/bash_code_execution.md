---
tool: bash_code_execution
harness: claude
source_path: Anthropic/tools/code-execution-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - code-execution-tool
---

# `bash_code_execution`

## 1. Description（模型可见描述）

The bash_execution tool enables execution of bash scripts in a secure sandboxed container environment.

When to use the bash_execution tool:
- File system operations requiring shell commands (moving, copying, renaming, organizing files)
- Text processing and manipulation using standard Unix tools (grep, sed, awk, cut, sort, etc.) that should not be done by the text editor tool
- Batch processing of multiple files using shell loops and wildcards
- System inspection tasks (checking file sizes, permissions, directory structures)
- Combining multiple command-line tools in pipelines for complex data processing
- Archive operations (tar, unzip, 7z, unrar) and file compression/decompression
- Converting between file formats using command-line utilities

When NOT to use the bash_execution tool:
- Complex data analysis or numerical computation (use text_editor to write a Python script instead, and then the bash to run the script)
- Tasks requiring advanced programming logic or data structures
- Simple questions that can be answered without executing commands
- Tasks that only require explaining shell concepts without actual execution

How it works:
- Scripts are saved to a temporary file and executed with bash
- Tool results will include stdout, stderr, and return code
- User-uploaded files are accessible in the directory specified by the INPUT_DIR environment variable. If you know the file path and don't need to open the full INPUT_DIR, then just open the file directly

OUTPUT_DIR behavior (CRITICAL - READ CAREFULLY):
- OUTPUT_DIR is a TEMPORARY export directory that exists ONLY for the duration of the current tool call
- The OUTPUT_DIR path changes with EVERY tool execution (e.g., `/files/output/abc123/` becomes `/files/output/xyz789/`)
- Files placed in OUTPUT_DIR are automatically exported to the user
- After the tool call completes, OUTPUT_DIR is DELETED and cannot be accessed in subsequent tool calls
- NEVER attempt to read from OUTPUT_DIR in a follow-up command - the directory won't exist
- Copying to OUTPUT_DIR is the final step - once done, the file is exported. NO verification needed or possible
- If you need to verify exported files, save a copy to a persistent location (e.g., `/tmp/`) BEFORE copying to OUTPUT_DIR

Common mistake to AVOID:  
WRONG: Turn 1: cp file.csv $OUTPUT_DIR/  
WRONG: Turn 2: cat $OUTPUT_DIR/file.csv  # FAILS - OUTPUT_DIR no longer exists!

Correct approach:  
RIGHT: Turn 1: cp file.csv `/tmp/file.csv` && cp `/tmp/file.csv` $OUTPUT_DIR/  
RIGHT: Turn 2: cat `/tmp/file.csv`  # Works - file persists in `/tmp/`

Script guidelines:
- Write POSIX-compliant bash scripts
- Use proper error handling and exit codes
- Quote variables appropriately to handle spaces in filenames
- Keep scripts clean and well-organized

Container environment:
- NO internet access available
- Filesystem persists across multiple executions within the same container
- Standard Unix utilities available (coreutils, findutils, grep, sed, awk, etc.)
- Archive tools: tar, unzip, 7z, unrar
- Additional tools: ripgrep, fd, sqlite3, jq, imagemagick
- Files and scripts written by the text_editor tool are persisted in the path provided by it, which defaults to `/tmp` unless specified otherwise
- Python libraries for PDF manipulation and data processing are pre-installed
- Do not try to install new packages and libraries with pip as there is no internet access

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The bash command to run. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "bash_code_execution",
  "parameters": {
    "properties": {
      "command": {
        "description": "The bash command to run.",
        "type": "string"
      }
    },
    "required": [
      "command"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
