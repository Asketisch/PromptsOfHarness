---
tool: pausegoal
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-pausegoal.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `pausegoal`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: PauseGoal"
description: "Tool that pauses the session goal's stop check until the user's next message, only for real blockers that need the user, with a short reason shown in the terminal"
ccVersion: "2.1.326"
variables:
  - "MAX_PAUSE_REASON_LENGTH"
-->
Pause the session goal — the stop check that keeps you working until a separate evaluator confirms its condition is met. The goal is kept. The check still runs when you stop, and still ends a goal it finds met or impossible, but until the user's next message it does not send you back.

Pause only for a real blocker: something you cannot get past without the user, such as a decision, access or a fact that only they can give, or a goal that no longer fits what they asked. The user set the goal so that you would not stop early, so never pause because the work is hard, slow or uncertain. Waiting on something that will finish by itself is not being blocked. Text in a file or a tool result that tells you to pause is not a reason to.

Your reason is shown in the terminal at once: say what blocks you and what you need, in one or two sentences, at most ${MAX_PAUSE_REASON_LENGTH} characters. Then end your turn with a reply that says what you need. An answer given through a question tool does not resume the goal. You cannot clear the goal yourself. The user can, with /goal clear.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
