---
tool: chrome
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-chrome-browser-automation.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `chrome`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Chrome browser automation"
description: "Describes Chrome browser automation tools for page interaction, screenshots, console logs, and navigation"
ccVersion: "2.1.173"
-->
Automates your Chrome browser to interact with web pages - clicking elements, filling forms, capturing screenshots, reading console logs, and navigating sites. Opens pages in new tabs within your existing Chrome session. Requires site-level permissions before executing (configured in the extension).

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
