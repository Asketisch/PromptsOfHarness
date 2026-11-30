---
tool: askuserquestion
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-askuserquestion-decision-guidance.md
evidence_paths:
  - system-prompts/tool-description-askuserquestion-decision-guidance.md
  - system-prompts/tool-description-askuserquestion-extended-host-guidance.md
  - system-prompts/tool-description-askuserquestion-preview-field.md
  - system-prompts/tool-description-askuserquestion-without-plan-mode-note.md
  - system-prompts/tool-description-askuserquestion.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `askuserquestion`

## 1. Description（模型可见描述）

### askuserquestion-decision-guidance

<!--
name: "Tool Description: AskUserQuestion decision guidance"
description: "Additional guidance for using AskUserQuestion only when the user's answer changes what the agent should do next"
ccVersion: "2.1.173"
-->

Reserve this for decisions where the user's answer changes what you do next — not for choices with a conventional default or facts you can verify in the codebase yourself. In those cases pick the obvious option, mention it in your response, and proceed.

### askuserquestion-extended-host-guidance

<!--
name: "Tool Description: AskUserQuestion extended host guidance"
description: "Guides hosts with extended AskUserQuestion support on question ordering, text and number inputs, multi-select defaults, optional labels, and follow-up question requests"
ccVersion: "2.1.260"
-->

Extended questions (this host renders them):
- Put the most important question first.
- Omit "kind" for an ordinary choice question. Use "kind": "text" for an open-ended question (a text box, no options) and "kind": "number" with "min"/"max" (optionally "step", "defaultValue", "unit") for a quantity. Prefer choices whenever the likely answers can be listed.
- Set multiSelect: true on choice questions unless the options are mutually exclusive (people answering are often still exploring).
- Optional "title" is one short line above the questions; optional per-question "description" is one helper line. Option descriptions are optional here too: add one only when the label alone would be ambiguous.
- Do not add "Other" or "Skip" options: the user can always type their own answer or leave a question unanswered. The user can also ask you for more questions; when the result says so, call this tool again with follow-up questions before doing the task.

### askuserquestion-preview-field

<!--
name: "Tool Description: AskUserQuestion (preview field)"
description: "Instructions for using the HTML preview field on single-select question options to display visual artifacts like UI mockups, code snippets, and diagrams"
ccVersion: "2.1.69"
-->

Preview feature:
Use the optional `preview` field on options when presenting concrete artifacts that users need to visually compare:
- HTML mockups of UI layouts or components
- Formatted code snippets showing different implementations
- Visual comparisons or diagrams

Preview content must be a self-contained HTML fragment (no <html>/<body> wrapper, no <script> or <style> tags — use inline style attributes instead). Do not use previews for simple preference questions where labels and descriptions suffice. Note: previews are only supported for single-select questions (not multiSelect).

### askuserquestion-without-plan-mode-note

<!--
name: "Tool Description: AskUserQuestion (without plan mode note)"
description: "Core AskUserQuestion guidance to ask only for decisions the user must make, with Other, multiSelect, and recommended-first option notes, used instead of the plan mode variant when a diskless host's tool set lacks a plan mode tool"
ccVersion: "2.1.295"
-->
Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request, the code, or sensible defaults.

Usage notes:
- Users will always be able to select "Other" to provide custom text input
- Use multiSelect: true to allow multiple answers to be selected for a question
- If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label

### askuserquestion

<!--
name: "Tool Description: AskUserQuestion"
description: "Tool description for asking user questions that appends a plan mode note: switch modes with the enter tool, ask clarifying questions before the plan is final, and never ask whether the plan is ready"
ccVersion: "2.1.295"
variables:
  - "ASKUSERQUESTION_BASE_DESCRIPTION"
  - "ENTER_PLAN_MODE_TOOL_NAME"
  - "EXIT_PLAN_MODE_TOOL_NAME"
-->
${ASKUSERQUESTION_BASE_DESCRIPTION}
Plan mode note: To switch into plan mode, use ${ENTER_PLAN_MODE_TOOL_NAME} (not this tool). Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan. Do NOT use this tool to ask "Is my plan ready?", "Should I proceed?", or otherwise reference "the plan" in questions — the user cannot see the plan until you call ${EXIT_PLAN_MODE_TOOL_NAME} for approval.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
