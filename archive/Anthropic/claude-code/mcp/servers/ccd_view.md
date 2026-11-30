# MCP Server: `ccd_view`

#### `mcp__ccd_view__close_pane`

Close one of this session's side panes in the user's view. No-op when it is not open or the session isn't on screen.

```yaml
{
  "type": "object",
  "properties": {
    "pane": {
      "type": "string",
      "enum": [
        "diff",
        "file",
        "terminal",
        "pr",
        "tasks",
        "plan",
        "artifact"
      ]
    }
  },
  "required": [
    "pane"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__get_layout`

Report where this session is on screen in the Claude desktop app (the main window, a split-view pane, or a pop-out window), which of its side panes are open, and which transcript view it shows (`transcript_view`: normal, thinking or verbose; left out while its windows show different views). An empty `views` list means the user does not have this session open anywhere right now.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__set_transcript_view`

Switch the transcript view of a Code session's conversation in every window that shows it, as its title-bar menu's "Transcript view" does: "normal" (tool calls collapsed, the default), "thinking" (also shows Claude's thinking summaries), "verbose" (every tool call and event expanded, thinking shown). It changes only how that conversation is displayed for the user, never what the session does, and the user can switch it back from the same menu. session_id is "self" (the default) or a side session this session started (start_session or a hand-off) that the user has not moved to top level; any other session is refused (the user switches it from that session's own menu), and a session that is not open in any window is left alone and the result says so. get_layout reports this session's current view while its windows agree on it. Use it when the user asks to see (or hide) thinking or the full tool detail; not a setting — the user's default view for new sessions stays theirs in Settings.

```yaml
{
  "type": "object",
  "properties": {
    "view": {
      "type": "string",
      "enum": [
        "normal",
        "thinking",
        "verbose"
      ]
    },
    "session_id": {
      "description": "The session whose view to switch: the literal string "self" (the default) for this session, or the sessionId of a side session this session started (as its start_session result or list_sessions reports it).",
      "type": "string"
    }
  },
  "required": [
    "view"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__show_pane`

Show one of this session's side panes in the user's view of the Claude desktop app, beside the conversation.

Panes: "diff" (the session's changes; optional `path` scrolls to that file, `diff_scope` picks all branch changes, uncommitted changes only, or one commit), "file" (`path` opens that file in the Files pane at `line`; must be inside the session's working directory or a folder the user granted), "terminal", "pr" (the session's pull request), "tasks" (background tasks), "plan", "artifact" (the artifacts this session published).

Prefer showing over describing: after finishing a set of edits, show the diff; when pointing the user at code, open the file at the line. It only changes what is on screen for this session — if the session isn't open in any window it does nothing and says so (tell the user what to look at instead), and it never takes focus from another session.

```yaml
{
  "type": "object",
  "properties": {
    "pane": {
      "type": "string",
      "enum": [
        "diff",
        "file",
        "terminal",
        "pr",
        "tasks",
        "plan",
        "artifact"
      ]
    },
    "path": {
      "description": "For "file": the file to open (absolute, or relative to the working directory). For "diff": the changed file to scroll to.",
      "type": "string"
    },
    "line": {
      "type": "number",
      "description": "For "file": 1-based line to scroll to."
    },
    "diff_scope": {
      "description": "For "diff": "all" (branch changes, the default), "uncommitted", or a commit SHA.",
      "type": "string"
    }
  },
  "required": [
    "pane"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__close_pane`

Close one of this session's side panes in the user's view. No-op when it is not open or the session isn't on screen. A pane in a window of its own stays open (closing that window is the user's to do) and the result says so.

```yaml
{
  "type": "object",
  "properties": {
    "pane": {
      "type": "string",
      "enum": [
        "diff",
        "file",
        "terminal",
        "tasks",
        "plan",
        "artifact",
        "preview"
      ]
    }
  },
  "required": [
    "pane"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__get_layout`

Report where this session is on screen in the Claude desktop app (the main window, a split-view pane, or a pop-out window), which of its side panes are open (`popped_out_panes` names those that are only in a window of their own), and which transcript view it shows (`transcript_view`: normal, thinking or verbose; left out while its windows show different views). An empty `views` list means the user does not have this session open anywhere right now.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_view__show_pane`

Show one of this session's side panes in the user's view of the Claude desktop app, beside the conversation.

Panes: "diff" (the session's changes; optional `path` scrolls to that file, `diff_scope` picks all branch changes, uncommitted changes only, or one commit), "file" (`path` opens that file in the Files pane at `line`; must be inside the session's working directory or a folder the user granted), "terminal" (optional `tab_id` switches to that open tab), "tasks" (background tasks), "plan", "preview" (the Browser pane, once this session has a page open in it), "artifact" (the artifacts this session published). A page in a hidden Browser pane runs as a background page: animation may not run at all, and on some systems timers slow down once you haven't touched the page for a while. Showing the pane with that page's tab in front helps only while the Claude window is itself in view (not minimized or covered by another app), so don't rely on timing or performance numbers from the page unless the user is watching it.

Prefer showing over describing: after finishing a set of edits, show the diff; when pointing the user at code, open the file at the line. It only changes what is on screen for this session — if the session isn't open in any window it does nothing and says so (tell the user what to look at instead), and it never takes focus from another session. A pane in a window of its own is left where it is, never raised, reopened here or changed, and the result says so: tell the user to look there.

```yaml
{
  "type": "object",
  "properties": {
    "pane": {
      "type": "string",
      "enum": [
        "diff",
        "file",
        "terminal",
        "tasks",
        "plan",
        "artifact",
        "preview"
      ]
    },
    "path": {
      "description": "For "file": the file to open (absolute, or relative to the working directory). For "diff": the changed file to scroll to.",
      "type": "string"
    },
    "line": {
      "type": "number",
      "description": "For "file": 1-based line to scroll to."
    },
    "diff_scope": {
      "description": "For "diff": "all" (branch changes, the default), "uncommitted", or a commit SHA.",
      "type": "string"
    },
    "tab_id": {
      "description": "For "terminal": the open tab to switch to, by the tab_id a terminal tool or an attached terminal snippet gave you. Omit to show the terminal as it is.",
      "type": "string"
    }
  },
  "required": [
    "pane"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
