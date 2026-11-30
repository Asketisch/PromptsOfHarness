---
tool: readfile
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-readfile-compact.md
evidence_paths:
  - system-prompts/tool-description-readfile-compact.md
  - system-prompts/tool-description-readfile.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `readfile`

## 1. Description（模型可见描述）

### readfile-compact

<!--
name: "Tool Description: ReadFile compact"
description: "Compact file-read tool description served to newer models — absolute path, default line cap, and image/PDF/notebook handling"
ccVersion: "2.1.288"
variables:
  - "MAX_LINES_CONSTANT"
  - "CONDITIONAL_LENGTH_NOTE"
  - "READ_FULL_FILE_NOTE"
  - "CAN_READ_PDF_FILES_FN"
  - "MODEL_ID"
  - "ADDITIONAL_READ_NOTE"
-->
Reads a file from the local filesystem.

- `file_path` must be an absolute path.
- Reads up to ${MAX_LINES_CONSTANT} lines by default.
${CONDITIONAL_LENGTH_NOTE}
${READ_FULL_FILE_NOTE}
- Reads images (PNG, JPG, …) and presents them visually.${CAN_READ_PDF_FILES_FN(MODEL_ID)?' Reads PDFs via the `pages` parameter (e.g. "1-5", max 20 pages/request; required for PDFs over 10 pages).':""} Reads Jupyter notebooks (.ipynb) as cells with outputs.
- Reading a directory, a missing file, or an empty file returns an error or system reminder rather than content.${ADDITIONAL_READ_NOTE}

### readfile

<!--
name: "Tool Description: ReadFile"
description: "Tool description for reading files"
ccVersion: "2.1.288"
variables:
  - "MAX_LINES_CONSTANT"
  - "CONDITIONAL_LENGTH_NOTE"
  - "READ_FULL_FILE_NOTE"
  - "CAN_READ_PDF_FILES_FN"
  - "MODEL_ID"
  - "ADDITIONAL_READ_NOTE"
-->
Reads a file from the local filesystem. You can access any file directly by using this tool.
Assume this tool is able to read all files on the machine. If the User provides a path to a file assume that path is valid. It is okay to read a file that does not exist; an error will be returned.

Usage:
- The file_path parameter must be an absolute path, not a relative path
- By default, it reads up to ${MAX_LINES_CONSTANT} lines starting from the beginning of the file
${CONDITIONAL_LENGTH_NOTE}
${READ_FULL_FILE_NOTE}
- This tool allows Claude Code to read images (eg PNG, JPG, etc). When reading an image file the contents are presented visually as Claude Code is a multimodal LLM.${CAN_READ_PDF_FILES_FN(MODEL_ID)?`
- This tool can read PDF files (.pdf). For large PDFs (more than 10 pages), you MUST provide the pages parameter to read specific page ranges (e.g., pages: "1-5"). Reading a large PDF without the pages parameter will fail. Maximum 20 pages per request.`:""}
- This tool can read Jupyter notebooks (.ipynb files) and returns all cells with their outputs, combining code, text, and visualizations.
- This tool can only read files, not directories. To list files in a directory, use the registered shell tool.
- You will regularly be asked to read screenshots. If the user provides a path to a screenshot, ALWAYS use this tool to view the file at the path. This tool will work with all temporary file paths.
- If you read a file that exists but has empty contents you will receive a system reminder warning in place of file contents.${ADDITIONAL_READ_NOTE}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
