---
tool: upload
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-upload-image.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `upload`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Upload image"
description: "Describes uploading fresh computer-tool screenshots to file inputs or drag-and-drop targets with bounded retries"
ccVersion: "2.1.268"
-->
Upload a screenshot you took with the computer tool's screenshot action to a file input or drag & drop target. Screenshot IDs expire a few minutes after capture, so take the screenshot of what you want to upload right before uploading. Don't reuse an ID that an upload already failed with: to retry, take a new screenshot of the same content, and retry that upload at most once (never after the user declined). This tool cannot upload user-attached images or other files; use file_upload with the file's path for those, if that tool is available. Supports two approaches: (1) ref - for targeting specific elements, especially hidden file inputs, (2) coordinate - for drag & drop to visible locations like Google Docs. Provide either ref or coordinate, not both.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
