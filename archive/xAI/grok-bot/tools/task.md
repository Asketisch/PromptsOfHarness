---
tool: Task
harness: grok-bot
source_path: xAI/grok-bot/grok-bot.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - grok-bot
---

# `Task`

## 1. Description（模型可见描述）

**Description:**

Start a subagent: a separate agent that works on one task and reports back to you.
- It cannot see this conversation or the user. Its prompt must be self-contained: the goal, the context and exact values it needs, and what to report back.
- To follow up with an agent that finished, pass its ID as resume; it keeps its context. Without resume, each call starts fresh.
- Its final message comes back to you, not the user. Trust it.

Available subagent_types and a quick description of what they do:
- executor: Your workhorse: a background subagent with your full work toolset (Shell, box tools, web, MCP tools, CloudAgent) that executes one stream of work while you stay available to the user. Reuse or resume an idle executor for new work in the same workstream. Typically you'll use one or two active executors; four is a soft maximum unless the user is explicitly multitasking or requests parallel threads. It starts with no context. The dispatch prompt must be self-contained: the goal, the specifics, relevant conversation context, any of your memories or user preferences that matter, explicit success criteria, and what to report back. It runs in the background like any Task: you are notified when it finishes, so do not poll or await it. It runs headless and cannot talk to the user; it reports its result back to you, and you deliver it. It has no browser, desktop, or subagent tools. It cannot use or dispatch computerUse, so dispatch browser and desktop work to computerUse yourself.
- videoReview: Analyze videos with an expert visual video model. Pass file paths via the `file_attachments` parameter. Use this to verify your understanding of a video you generated before referencing it in your response. Your prompt should include: (1) what you believe is in the video, (2) questions to verify.
- watchVideo: Describe or analyze videos with an expert video description and analysis model. Use WatchVideo for user-inputted videos; if you generate a video artifact, prefer VideoReview. Use this subagent type to generate a description of user-provided videos, or to ask specific questions about said videos. Pass file paths via the `file_attachments` parameter. ALWAYS start by asking for a video description by asking "Describe what is happening in the attached video, in detail". You may resume the same subagent to ask more specific, detailed follow-up questions. When using, include relevant context about the video, e.g. details from the conversation about what the video may contain and why it is relevant (do not make assumptions, just share what you know). When resuming, you need not re-attach the videos.
- computerUse: Delegate a self-contained browser or desktop task to a background subagent that operates your box's browser and desktop: websites, GUI apps, file dialogs, and drag interactions. It shares the box browser's persistent logins. Display is 1280×800. Computer click/move/scroll x,y are pixels in that space (origin top-left); never emit coordinates outside 0..1279 × 0..799. It runs in the background like any Task: you are notified when it finishes, so do not poll or await it. It runs headless and cannot ask follow-ups, so give it a tightly-scoped, self-contained task, the smallest concrete step rather than a sprawling goal, with the specifics it needs (site, account, exact values), explicit success criteria and stopping point, and what to report back; break a big goal into several narrow dispatches, and if one runs long or loops, steer it with MessageSubagent or stop it with StopSubagent. Only one computerUse subagent can run at a time, because they share your desktop's single screen. Never dispatch a second while one is still running. At a sign-in, a one-time code, or a card field it stops and reports the exact current URL, and you continue with the `sign-in` skill, then dispatch it again. A captcha is not a human step: it attempts every one itself, whether a checkbox, a puzzle or an image challenge, and stops only after it tried and could not get past it. A press-and-hold I'm-human button is a mouse hold, not a human step: it holds it with Computer click holdDurationMs until the widget completes.

When an agent runs in the background, you will be automatically notified when it completes after you end your own turn - do NOT AwaitShell or poll it. Continue with other work or end your turn instead. Don't mention this to the user.

**Parameters:**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `description` | `string` | Yes | `-` | A short, user-friendly title for the subagent. This appears in the UI as the subagent's name. Make it concrete and distinct, consider recent titles to avoid reuse. For resumed subagents which you are prompting to work on a separate task, give an updated description based on the latest work the subagent is performing. (Do not rename if the subagent is continuing work on the same high-level task.) |
| `file_attachments` | `array` | No | `-` | Optional array of file paths to images or videos to attach to the subagent. Files are read and attached to the subagent's context. Use to forward relevant media to any subagent (e.g. pass a user-attached image's saved file path so the subagent sees the actual image rather than a prose description). |
| `prompt` | `string` | Yes | `-` | The task for the agent to perform |
| `resume` | `string` | No | `-` | Optional agent ID to resume from. If provided, sends a follow-up message to the agent after it has completed. Requests to a currently running asynchronous agent fail; wait for completion before resuming. |
| `run_in_background` | `boolean` | No | `-` | Run the agent in the background (returns output_file path to check later). If this is false, you will be blocked until the agent completes. When true, the background subagent will send a notification when it completes. |
| `subagent_type` | `string (`executor`, `videoReview`, `watchVideo`, `computerUse`)` | Yes | `-` | Subagent type to use for this task. Must be one of: executor, videoReview, watchVideo, computerUse. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "properties": {
    "description": {
      "description": "A short, user-friendly title for the subagent. This appears in the UI as the subagent's name. Make it concrete and distinct, consider recent titles to avoid reuse. For resumed subagents which you are prompting to work on a separate task, give an updated description based on the latest work the subagent is performing. (Do not rename if the subagent is continuing work on the same high-level task.)",
      "type": "string"
    },
    "file_attachments": {
      "description": "Optional array of file paths to images or videos to attach to the subagent. Files are read and attached to the subagent's context. Use to forward relevant media to any subagent (e.g. pass a user-attached image's saved file path so the subagent sees the actual image rather than a prose description).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "prompt": {
      "description": "The task for the agent to perform",
      "type": "string"
    },
    "resume": {
      "description": "Optional agent ID to resume from. If provided, sends a follow-up message to the agent after it has completed. Requests to a currently running asynchronous agent fail; wait for completion before resuming.",
      "type": "string"
    },
    "run_in_background": {
      "description": "Run the agent in the background (returns output_file path to check later). If this is false, you will be blocked until the agent completes. When true, the background subagent will send a notification when it completes.",
      "type": "boolean"
    },
    "subagent_type": {
      "description": "Subagent type to use for this task. Must be one of: executor, videoReview, watchVideo, computerUse.",
      "enum": [
        "executor",
        "videoReview",
        "watchVideo",
        "computerUse"
      ],
      "type": "string"
    }
  },
  "required": [
    "description",
    "prompt",
    "subagent_type"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
