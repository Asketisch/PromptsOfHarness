---
tool: grep
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-grep-compact.md
evidence_paths:
  - system-prompts/tool-description-grep-compact.md
  - system-prompts/tool-description-grep.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `grep`

## 1. Description（模型可见描述）

### grep-compact

<!--
name: "Tool Description: Grep compact"
description: "Compact Grep tool description served to newer models — ripgrep-backed content search preferred over raw grep/rg, with permission-UI integration"
ccVersion: "2.1.178"
variables:
  - "BASH_TOOL_NAME"
-->
Content search built on ripgrep. Prefer this over `grep`/`rg` via ${BASH_TOOL_NAME} — results integrate with the permission UI and file links.

- Full regex syntax (e.g. "log.*Error", "function\s+\w+"). Ripgrep, not grep — escape literal braces (`interface\{\}`).
- Filter with `glob` (e.g. "**/*.tsx") or `type` (e.g. "js", "py", "rust").
- `output_mode`: "content" (matching lines), "files_with_matches" (paths only, default), or "count".
- `multiline: true` for patterns that span lines.

### grep

<!--
name: "Tool Description: Grep"
description: "Tool description for content search using ripgrep"
ccVersion: "2.1.235"
variables:
  - "GREP_TOOL_NAME"
  - "BASH_TOOL_NAME"
  - "SUBAGENT_STEERING_MODE_FN"
  - "AGENT_TOOL_NAME"
-->
A powerful search tool built on ripgrep

  Usage:
  - ALWAYS use ${GREP_TOOL_NAME} for search tasks. NEVER invoke `grep` or `rg` as a ${BASH_TOOL_NAME} command. The ${GREP_TOOL_NAME} tool has been optimized for correct permissions and access.
  - Supports full regex syntax (e.g., "log.*Error", "function\s+\w+")
  - Filter files with glob parameter (e.g., "*.js", "**/*.tsx") or type parameter (e.g., "js", "py", "rust")
  - Output modes: "content" shows matching lines, "files_with_matches" shows only file paths (default), "count" shows match counts
${SUBAGENT_STEERING_MODE_FN()==="default"?`  - Use ${AGENT_TOOL_NAME} tool (if available) for open-ended searches requiring multiple rounds
`:""}  - Pattern syntax: Uses ripgrep (not grep) - literal braces need escaping (use `interface\{\}` to find `interface{}` in Go code)
  - Multiline matching: By default patterns match within single lines only. For cross-line patterns like `struct \{[\s\S]*?field`, use `multiline: true`

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
