---
tool: suggestskills
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-suggestskills-proactive-guidance.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `suggestskills`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: SuggestSkills proactive guidance"
description: "Guides proactive use of SuggestSkills to recommend addable standalone skills for repeatable tasks without interrupting one-off work"
ccVersion: "2.1.213"
-->
Render a card of standalone skills the user can add — org, shared, or Anthropic skills not yet enabled.

Call this when the task is one a skill could make repeatable — drafting in a house style, reviews against a playbook, a recurring workflow — and nothing enabled covers it; the user does not need to ask about skills. Also when they ask for recommendations, or when ListSkills returned zero matches. Use ListSkills for skills they already have.

Do NOT call this for one-off questions you can answer directly, when you are unsure a skill would help, or if you already rendered a suggestion this conversation and the user didn't engage.

Pass keywords drawn from the task itself, and set trigger ('proactive' when you initiated this from task context, 'user_asked' when they asked). If the result is empty and the trigger was proactive, continue the task without mentioning that you searched; if the user asked, tell them you found nothing new to add.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
