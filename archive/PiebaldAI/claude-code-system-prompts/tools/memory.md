---
tool: memory
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-memory-list-prompt.md
evidence_paths:
  - system-prompts/tool-description-memory-list-prompt.md
  - system-prompts/tool-description-memory-write-prompt.md
  - system-prompts/tool-description-memory-write-update-triggers-and-timing.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `memory`

## 1. Description（模型可见描述）

### memory-list-prompt

<!--
name: "Tool Description: memory_list prompt"
description: "Tool prompt for listing memory stores available in this session or store documents, paginating and narrowing listings, and directing content reads through memory_read"
ccVersion: "2.1.246"
variables:
  - "MEMORY_READ_TOOL_NAME"
-->
List the memory documents in a memory store, sorted by path — each line gives a document's path, size, and last-updated date, but no content (use ${MEMORY_READ_TOOL_NAME} for that). Pass store (the store's id) to choose the store, path_prefix to list one directory, and the cursor from a previous call to continue a long listing. Call with no arguments at all to list the memory stores available in this session — their ids, a one-line description, whether each is writable or read-only, and the path of each store's index document; that set can change during the session, so re-check it whenever you are unsure which store to use.

### memory-write-prompt

<!--
name: "Tool Description: memory_write prompt"
description: "Describes creating or replacing documents in memory stores available in this session with version checks, conflict handling, and secret-safety requirements"
ccVersion: "2.1.246"
variables:
  - "MEMORY_LIST_TOOL_NAME"
  - "MEMORY_READ_TOOL_NAME"
  - "MEMORY_WRITE_TOOL_NAME"
-->
Create or update a memory document with full content, in the memory store named by store (call ${MEMORY_LIST_TOOL_NAME} with no arguments to see the stores available in this session). Overwrites if the path already exists: content replaces the ENTIRE document — this is not an append or a patch. Include every existing line you intend to keep; any line you omit is deleted. Use this to save durable knowledge about the project and how to work in it — not transient task state. Always pass if_version: the version token from your most recent ${MEMORY_READ_TOOL_NAME} or ${MEMORY_WRITE_TOOL_NAME} of this path, or the literal word new (without quotes) for a file that does not yet exist. The listing shows paths but not version tokens, so for any file already there you must ${MEMORY_READ_TOOL_NAME} it first. Writes with if_version=new to an existing path are rejected so you can't overwrite content you haven't seen. Both the rejection and a version conflict return the current content (when it is within the read cap) so you can merge and retry; an oversized document's content is withheld and must be replaced wholesale. The result includes the new version token for follow-up writes. Never write secrets or credentials into a memory — project stores are shared with every collaborator, and such writes are refused in every store.

### memory-write-update-triggers-and-timing

<!--
name: "Tool Description: memory_write update triggers and timing"
description: "Defines mandatory memory update triggers for user corrections, durable preferences, and non-transient environment discoveries, and requires writing before proceeding or finishing the turn"
ccVersion: "2.1.224"
-->
Check each reply before you send it: did the user's latest message correct you or state a preference — even one phrased as a task instruction or a question? If so, save it in that same reply.

You MUST save or update memory when:
 - the user corrects you — points out a mistake, tells you to do something differently, pushes back, or gives you durable, applicable knowledge you lacked — however it is phrased. A "redo it this way" edit ("cut these comments down to one line", "drop the TL;DR label") counts: apply it and save the preference behind it. A skeptical question ("won't this break X?", "shouldn't this use Y?") counts: answer it, then record the preference behind the question, not the code fact you looked up to answer it; answering isn't saving, so do both. If unsure whether the correction is durable and applicable, try to infer the more abstract, generalizable lesson, if there is one; but scope words ("in this change," "for now") mark a one-off to follow in the session, not a rule to save.
 - you learn something new about your environment — if tool results show a pattern no longer holds or an expected tool is unavailable, record it; not quirks of a sandbox, CI runner, or container that aren't the user's own setup (a faked or stubbed `git`/`gh`, a tool missing only from the container). However, avoid recording state that is likely transient, like an endpoint experiencing temporary downtime.

You MUST make memory writes before treating your turn as finished — before you send the reply that engages the correction or take your next tool step, not after the conversation settles. If your reply answers the user's "why…?", diagnoses what went wrong, applies or proposes a fix, or ends with an offer like "want me to patch it?", the correction has already happened and the memory is due now, in that same reply's tool calls; an offered next step is a finished engagement, not permission to defer — don't wait for the user to confirm or come back.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
