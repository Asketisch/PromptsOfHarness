---
tool: browserbatch
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-browserbatch.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `browserbatch`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: BrowserBatch"
description: "Tool description for BrowserBatch, which executes multiple browser tool calls sequentially in one round trip"
ccVersion: "2.1.120"
-->
Execute a sequence of browser tool calls in ONE round trip. Each item is {name, input} where input is exactly what you'd pass to that tool standalone. Actions execute SEQUENTIALLY (not in parallel) and stop on the first error. Use this tool extensively to quickly execute work whenever you can predict two or more steps ahead — e.g. navigate, click a field, type, press Return, screenshot. Each tool's own permission check runs per item — if an action navigates to a domain without permission, the next item's check fails and the batch stops. Screenshots and other images are returned interleaved with outputs; coordinates you write in THIS batch refer to the screenshot taken BEFORE this call. browser_batch cannot be nested.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
