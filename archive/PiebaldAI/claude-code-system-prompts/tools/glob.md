---
tool: glob
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-glob-compact.md
evidence_paths:
  - system-prompts/tool-description-glob-compact.md
  - system-prompts/tool-description-glob.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `glob`

## 1. Description（模型可见描述）

### glob-compact

<!--
name: "Tool Description: Glob compact"
description: "Compact Glob tool description served to newer models — file pattern matching returning paths sorted by modification time"
ccVersion: "2.1.178"
-->
Fast file pattern matching. Supports glob patterns like "**/*.js" or "src/**/*.ts". Returns matching file paths sorted by modification time.

### glob

<!--
name: "Tool Description: Glob"
description: "Tool description for file pattern matching and searching by name"
ccVersion: "2.1.215"
-->
- Fast file pattern matching tool that works with any codebase size
- Supports glob patterns like "**/*.js" or "src/**/*.ts"
- Returns matching file paths sorted by modification time
- Use this tool when you need to find files by name patterns

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
