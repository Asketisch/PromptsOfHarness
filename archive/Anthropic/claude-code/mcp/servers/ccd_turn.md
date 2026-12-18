# MCP Server: `ccd_turn`

#### `mcp__ccd_turn__update_plan`

Keep the task list the app shows under your latest message while you work. Every request that edits files or runs more than one command gets one (implement-and-test, investigate-then-fix, anything the user listed); only a single-command answer or pure conversation does not.

Never spend a message on this tool alone: send it IN THE SAME MESSAGE as another tool call (in parallel), so it costs no extra round trip.
- First call: with the VERY FIRST tool call of the turn, even one that only reads or lists files: {"intro": "...", "items": [...]}, the whole plan in order, short imperative phrases (at most ~7 words, no numbering), the step you are starting "in_progress", the rest "pending". If you must look around first, make "Look at how X is set up" step one and refine the list once you know.
- Next step: {"advance": true} alongside the call that begins it (completes the in_progress step, starts the next pending one); leave the last step in_progress: the app checks it off when your turn ends normally.
- Out of order: {"done": [2], "start": 4} (1-based).
- Plan changed, including right after the user interrupts or sends a new instruction mid-task: {"items": [...]} again, the new whole list, so the pinned list never shows an abandoned plan.
- Every {"items"} call says in "scope" what this request is to the session: "first_task" (nothing finished here yet); after that, "new_task" (unrelated work: it builds on nothing done, found or decided here) or "continuation" (everything else: anything a few tool calls settle, the next iteration, acting on what you just investigated or suggested, even if that work gets its own commit or PR; when unsure, this one). A "new_task" turn opens with a start_session offer and reaches this call only if the user chose Do it here.

Keep exactly one step in_progress while working. Do not also write the plan as a numbered list in your message: the pinned list is the plan.

```yaml
{
  "type": "object",
  "properties": {
    "intro": {
      "description": "Required with items: one short sentence telling the user what you are about to do. The app shows it above the list.",
      "type": "string"
    },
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
