---
tool: navigate
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-navigate-tab-cleanup-guidance.md
evidence_paths:
  - system-prompts/tool-description-navigate-tab-cleanup-guidance.md
  - system-prompts/tool-description-navigate.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `navigate`

## 1. Description（模型可见描述）

### navigate-tab-cleanup-guidance

<!--
name: "Tool Description: Navigate tab cleanup guidance"
description: "Requires closing automatically opened browser tabs when they are no longer needed unless the user wants them kept open"
ccVersion: "2.1.268"
-->
A tab opened for you this way is yours to clean up, the same as one from tabs_create_mcp: close it with tabs_close_mcp once you no longer need it and before finishing your task, unless the user asked to see it or wants it kept open.

### navigate

<!--
name: "Tool Description: Navigate"
description: "Describes the browser navigate tool for opening URLs and moving forward or backward in tab history"
ccVersion: "2.1.268"
-->
Navigate to a URL, or go forward/back in browser history. tabId may be omitted for URL navigation when calling navigate STANDALONE (not inside browser_batch): tabs_context_mcp{createIfEmpty:true} is called for you and the first tab in the session's group is navigated — its result is appended to this call's output so you have the tab list and ids for subsequent calls. Inside browser_batch, navigate (and other tools that act on a page) requires an explicit tabId. Pass an explicit tabId when you need a specific tab or when the session's group has multiple tabs whose state you must preserve. tabId is required for url:"back"/"forward".

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
