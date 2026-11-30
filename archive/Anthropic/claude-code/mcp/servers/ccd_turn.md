# MCP Server: `ccd_turn`

#### `mcp__ccd_turn__update_plan`

Keep the task list the app shows under your latest message while you work. Every request that edits files or runs more than one command gets one (implement-and-test, investigate-then-fix, anything the user listed); only a single-command answer or pure conversation does not.

Never spend a message on this tool alone: send it IN THE SAME MESSAGE as another tool call (in parallel), so it costs no extra round trip.
- First call: with the VERY FIRST tool call of the turn, even one that only reads or lists files: {"items": [...]}, the whole plan in order, short imperative phrases (at most ~7 words, no numbering), the step you are starting "in_progress", the rest "pending". If you must look around first, make "Look at how X is set up" step one and refine the list once you know.
- Next step: {"advance": true} alongside the call that begins it (completes the in_progress step, starts the next pending one); after the last step, advance alongside wrap_up.
- Out of order: {"done": [2], "start": 4} (1-based).
- Plan changed, including right after the user interrupts or sends a new instruction mid-task: {"items": [...]} again, the new whole list, so the pinned list never shows an abandoned plan.
- Every {"items"} call says in "scope" what this request is to the session: "first_task" (nothing finished here yet); after that, "new_task" (unrelated work: it builds on nothing done, found or decided here) or "continuation" (everything else: anything a few tool calls settle, the next iteration, acting on what you just investigated or suggested, even if that work gets its own commit or PR; when unsure, this one). A "new_task" turn opens with a start_session offer and reaches this call only if the user chose Do it here.

Keep exactly one step in_progress while working and none when everything is done. Do not also write the plan as a numbered list in your message: the pinned list is the plan.

```yaml
{
  "type": "object",
  "properties": {
    "scope": {
      "type": "string",
      "enum": [
        "first_task",
        "continuation",
        "new_task"
      ],
      "description": "Required with items: "first_task", "continuation" or "new_task" (see the tool description). Omit on advance / done / start updates."
    },
    "items": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "content": {
            "type": "string"
          },
          "status": {
            "type": "string",
            "enum": [
              "pending",
              "in_progress",
              "completed"
            ]
          },
          "session": {
            "description": "When you delegated this step to a session you started: that session's short name (from start_session's result). The app shows its live state on the step.",
            "type": "string"
          }
        },
        "required": [
          "content",
          "status"
        ],
        "additionalProperties": {}
      },
      "description": "The whole plan, in order (1–12 steps); replaces the previous list."
    },
    "advance": {
      "type": "boolean"
    },
    "done": {
      "type": "array",
      "items": {
        "type": "number"
      }
    },
    "start": {
      "type": "number"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_turn__wrap_up`

Fill the "next step" box the app shows at the end of your turn: a two-or-three-sentence recap and, when this turn leaves the user a decision to make or a step to take, one question and buttons that answer it; a turn with nothing pending ends with the recap alone, and the app then draws no box. Call it once in EVERY turn in which you kept a task list, changed files, ran commands, or completed multi-step work: when this turn's work is done, before any closing message (it also checks off the task list; no closing update_plan is needed). Skip it for short answers, pure conversation, or a brief read-and-explain turn — a reply that names a follow-up is not brief: ask or propose it, and call this.

Your closing message is ordinary text right after this call, the last thing you say this turn: your answer to the user in full, which the recap never replaces. Never write it before this call, where it can reach the user cut to a short summary. The result says whether the box shows your question: ask in the message only a question it does not show.

Fields (write recap last) — ask and recap are said to the user, in the second person; a reply button's label is the user's words back to you:
- ask (with actions, only when the next move is the user's call — a choice of approach, a go-ahead to fix, commit, push, post or send, an approval): just that ONE decision in one short sentence, never two joined by "and" ("Which fix first?"), with no reason or recommendation and without listing the options the buttons give: your pick, actions[0], is drawn as the primary button. At most 100 characters.
- recap: what is now true or changed, then where it stands, including what is not done or not verified (for example: nothing committed, or not checked in the app). Two or three short sentences, about 40 words / 300 characters, in the project's own words. No recommendation here.

Every field is a top-level parameter holding plain prose (actions: a JSON array); none contains markup or another field.

```yaml
{
  "type": "object",
  "properties": {
    "ask": {
      "description": "The one question (≤100 chars) when the next move is the user's call — a choice, a go-ahead (to act here on what this turn found, say), an approval: the decision alone, with no reason or recommendation and without listing the options the buttons give (actions[0] is your pick). Like the recap, never point at anything else in the conversation. Omit it, and actions, when nothing waits on the user.",
      "type": "string"
    },
    "blocked": {
      "description": "true when your work stops here until the user answers (the app marks the session as waiting on them); omit when the answer can wait.",
      "type": "boolean"
    },
    "actions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "action": {
            "type": "string",
            "enum": [
              "commit",
              "create_pr",
              "merge",
              "fix_ci",
              "address_comments",
              "resolve_conflicts",
              "verify",
              "archive",
              "new_session"
            ],
            "description": "An app action update_plan's result listed as available, or one your own work this turn made available; others are refused, and one that later stops being available is dropped (as actions[0], with your ask and other answers), so do not guess. Offer commit, create_pr or verify only once the work the user asked for is done, not every turn. Omit for a reply."
          },
          "label": {
            "description": "For a reply: the button text, 1–3 words (4 only when three cannot say it) / 24 characters — "Yes, fix 1", "Not now": a button, not a sentence. A click sends it to you as the user's answer. Never a go-ahead to commit: that is the commit app action. No leading / or !. Ignored for an app action.",
            "type": "string"
          }
        },
        "additionalProperties": {}
      },
      "description": "1–2 buttons, recommendation first. They are answers to your ask: the first accepts your recommendation, and another is there only when it is a realistic alternative the user might pick instead — not a menu of everything you mentioned. When blocked is true, they are the most likely answers to your question. While Auto-fix is on for the session's PR, none offers to watch it, fix CI, resolve conflicts or address comments. Never repeat an offer the user passed over, as an app action, a reply or a question in your closing message, unless what it acts on has changed since or they bring it up."
    },
    "recap": {
      "description": "Two or three short sentences to the user (≤300 chars): what is now true or changed, then where it stands, including what is not done or not verified. Its first sentence is the sidebar status. It must stand on its own, since it is also read away from the transcript and the box draws under anything you write after this call: never point at anything else in the conversation ("listed below", "see above", "in my message").",
      "type": "string"
    }
  },
  "required": [
    "recap"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
