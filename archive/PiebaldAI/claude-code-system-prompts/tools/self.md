---
tool: self
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-self-hosted-runner-requeue-session.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `self`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Self-hosted runner requeue session"
description: "Describes requeuing an assigned self-hosted runner session away from a failing runner and surfacing the equivalent Admin UI path"
ccVersion: "2.1.331"
-->
Requeue an assigned session onto a different runner. Appends the observed runner to the session's excluded_runner_ids so the queue pop doesn't immediately hand it back. Takes session_id + runner_id (the runner the caller observed failing). Only write operation in the doctor tool suite.${"\nThe result includes an `equivalent.ui` string with the Admin-UI path. Surface it to the operator so they can repeat the action without you.\nAuth: handled internally via the operator's `claude auth login` OAuth session — secrets never enter the conversation."}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
