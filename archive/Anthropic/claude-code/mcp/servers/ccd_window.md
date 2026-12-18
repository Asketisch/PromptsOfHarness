# MCP Server: `ccd_window`

#### `mcp__ccd_window__close_split`

Close a split-view pane that you opened with open_session_in (target "split"), never a pane or window the user arranged. The session in it keeps running; only the pane goes away, and one with the user's unsaved work stays. session_id picks which of your panes to close; omit it to close the most recent one still open. Acts only while this session is showing in the main window. A side chat shown beside its main session can't use this.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "The session whose pane to close (one you opened). Omit for the most recent.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__get_window_layout`

Describe the app's window layout right now: the main window's tab ("code" is the Code tab; the label on screen of any other can differ), its split-view panes (session ids, col and row, which one is focused; an `expanded_pane` covers the others; `set_aside_panes` wait until the window has room again), pop-out (floating) windows and what they show, whether the sidebar is collapsed, and where this session is showing, if anywhere (for a side chat, `side_chat_of` names the session it sits under; shown in "a side chat view" it can't arrange the window). Read-only. Use it before rearranging or explaining the app's windows, or to check whether the user can currently see this session. The user can swap panes without your being told, so call it again each time they name a session by its place ("the one on the right").

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__open_session_in`

Show another Code session next to this one. Layout only: nothing of yours is sent to that session; showing it counts as the user opening it, so a cut-off turn there may resume. The typical use is right after start_session returns a session_id: open that session in split view beside this one so the user can watch it work.

session_id is this session ("self"), a session this session started (start_session) or, for "split" only and from a session that the user opened and whose Claude Code runs on this computer, any other of the user's Code sessions (list_sessions); for one this session did not start, the app asks the user first, unless Bypass permissions mode or Auto mode was set for this session in the app; in either it may still ask. "window" and "focus" take only this session and the sessions it started; for any other, ask the user to open it from the sidebar.

target:
- "split": add it as a split-view pane in the main window, where this session must be showing. An archived session this one did not start is refused; unarchive it first. If the tool says it can't do the split from here, tell the user how: In the main window, drag it from the sidebar to where you want it, or right-click it and choose Open in → Split view.
- "window": open it in a new pop-out (floating) window (shown without taking keyboard focus).
- "focus": show it in the main window's main pane, in place of what that pane shows. Refused while that pane holds unsaved work, or the user's cursor is in a text field or terminal, the message box they just wrote in included; "split" leaves both in place.

Acts only while this session is on screen. A side chat shown beside its main session can't use this. If the user is looking at another session or tab, it changes nothing and says so; don't retry, just say where to find the session. Already-visible targets are reported as no-ops. OS window focus is never changed.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "The session to show: a session_id from start_session or list_sessions, or "self".",
      "type": "string"
    },
    "target": {
      "type": "string",
      "enum": [
        "split",
        "window",
        "focus"
      ],
      "description": ""split" | "window" | "focus". See the tool description."
    },
    "cwd": {
      "description": "Reserved for the Claude app. Never set this yourself.",
      "type": "string"
    },
    "prompt": {
      "description": "Reserved for the Claude app. Never set this yourself.",
      "type": "string"
    }
  },
  "required": [
    "session_id",
    "target"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__set_sidebar_collapsed`

Collapse (true) or expand (false) the main window's sidebar (the list of sessions, not a session's panes or tabs), e.g. collapse it before showing something wide, and expand it again afterwards if you were the one who collapsed it. Acts only while this session is showing in the main window; already-in-that-state is reported as a no-op, and a window too narrow to show the sidebar can't be expanded.

```yaml
{
  "type": "object",
  "properties": {
    "collapsed": {
      "description": "true = collapse, false = expand.",
      "type": "boolean"
    }
  },
  "required": [
    "collapsed"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
