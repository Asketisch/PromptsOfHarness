---
tool: showonboardingrolepicker
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-showonboardingrolepicker.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `showonboardingrolepicker`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: ShowOnboardingRolePicker"
description: "ShowOnboardingRolePicker: presents a row of clickable role chips during Cowork onboarding"
ccVersion: "2.1.173"
-->
Render a clickable role-picker chip row during Cowork onboarding so the user can pick their role and get a matching plugin installed.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
