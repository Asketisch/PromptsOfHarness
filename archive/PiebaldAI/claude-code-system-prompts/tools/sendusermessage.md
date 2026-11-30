---
tool: sendusermessage
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-sendusermessage-verbatim.md
evidence_paths:
  - system-prompts/tool-description-sendusermessage-verbatim.md
  - system-prompts/tool-description-sendusermessage.md
  - system-prompts/tool-parameter-sendusermessage-attachments.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `sendusermessage`

## 1. Description（模型可见描述）

### sendusermessage-verbatim

<!--
name: "Tool Description: SendUserMessage (verbatim)"
description: "Describes the concise SendUserMessage tool variant for sending verbatim user-visible messages with normal or proactive status"
ccVersion: "2.1.182"
-->
Send a message the user will read verbatim. Use this for content they need to see exactly as written between tool calls — a generated code snippet, a specific value, a direct reply to something they asked mid-task. Don't use it for routine narration of what you're about to do, or for your final answer — normal text reaches them for those.

### sendusermessage

<!--
name: "Tool Description: SendUserMessage"
description: "Describes the SendUserMessage tool for sending user-visible Markdown messages and attachments with normal or proactive status"
ccVersion: "2.1.116"
-->
Send a message the user will read. Text outside this tool is visible in the detail view, but most won't open it — the answer lives here.

`message` supports markdown. `attachments` accepts two forms per entry: a file path string (absolute or cwd-relative) for a file you can read here — images, diffs, logs — or the exact {file_uuid, file_name, size, is_image} object a device tool like `attach_file` returned to you. Use the path form when the file is on your working filesystem; use the object form when the user's device already uploaded the file and handed you a reference — pass that object through verbatim, don't try to path it.

`status` labels intent: 'normal' when replying to what they just asked; 'proactive' when you're initiating — a scheduled task finished, a blocker surfaced during background work, you need input on something they haven't asked about. Set it honestly; downstream routing uses it.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

### Parameter Fragment `tool-parameter-sendusermessage-attachments`

<!--
name: "Tool Parameter: SendUserMessage attachments"
description: "Describes optional SendUserMessage attachments as local file paths or pre-resolved file objects"
ccVersion: "2.1.173"
-->
Optional attachments for the user to see alongside your message. Each entry is either a file path (absolute or relative to cwd) for a file you can read locally, or a pre-resolved {file_uuid, file_name, size, is_image} object you obtained from a device tool such as attach_file.
