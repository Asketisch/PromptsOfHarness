# MCP Server: `ccd_window`

#### `mcp__ccd_window__close_split`

Close a split-view pane that you opened with open_session_in (target "split"), never a pane or window the user arranged. The session in it keeps running; only the pane goes away. session_id picks which of your panes to close; omit it to close the most recent one still open. Acts only while this session is on screen.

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

Describe the app's window layout right now: the main window's tab, its split-view panes (session ids, which one is focused), sessions open in pop-out windows, whether the sidebar is collapsed, and where this session is showing, if anywhere. Read-only. Use it before rearranging, or to check whether the user can currently see this session.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__open_session_in`

Show another Code session next to this one. Layout only: nothing is sent to that session, and it keeps running either way. The typical use is right after start_session returns a session_id: open that session in split view beside this one so the user can watch it work.

session_id must be this session ("self") or a session this session started (start_session); for any other session, ask the user to open it.

target:
- "split": add it as a split-view pane in the window where this session is showing.
- "window": open it in its own pop-out window (shown without taking keyboard focus).
- "focus": show it in this window's main pane, like clicking its sidebar row. Refused while the user's cursor is in a text field or terminal.

Acts only while this session is on screen. If the user is looking at another session or tab, it changes nothing and says so; don't retry, just say where to find the session. Already-visible targets are reported as no-ops. OS window focus is never changed.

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
    }
  },
  "required": [
    "target"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__set_sidebar_collapsed`

Collapse (true) or expand (false) the main window's sidebar, e.g. collapse it before showing something wide, and expand it again afterwards if you were the one who collapsed it. Acts only while this session is showing in the main window; already-in-that-state is reported as a no-op, and a window too narrow to show the sidebar can't be expanded.

```yaml
{
  "type": "object",
  "properties": {
    "collapsed": {
      "description": "true = collapse, false = expand.",
      "type": "boolean"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_window__open_session_in`

Show another Code session next to this one. Layout only: nothing is sent to that session, and it keeps running either way. The typical use is right after start_session returns a session_id: open that session in split view beside this one so the user can watch it work.

session_id must be this session ("self") or a session this session started (start_session); for any other session, ask the user to open it from the sidebar. For split view, tell them how: In the main window, drag it from the sidebar to where you want it, or right-click it and choose Open in → Split view.

target:
- "split": add it as a split-view pane in the window where this session is showing.
- "window": open it in its own pop-out window (shown without taking keyboard focus).
- "focus": show it in this window's main pane, like clicking its sidebar row. Refused while the user's cursor is in a text field or terminal.

Acts only while this session is on screen. If the user is looking at another session or tab, it changes nothing and says so; don't retry, just say where to find the session. Already-visible targets are reported as no-ops. OS window focus is never changed.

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

Collapse (true) or expand (false) the main window's sidebar, e.g. collapse it before showing something wide, and expand it again afterwards if you were the one who collapsed it. Acts only while this session is showing in the main window; already-in-that-state is reported as a no-op, and a window too narrow to show the sidebar can't be expanded.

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
