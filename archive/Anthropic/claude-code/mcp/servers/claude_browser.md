# MCP Server: `Claude_Browser`

#### `mcp__Claude_Browser__browser_batch`

Execute a sequence of Browser pane tool calls in ONE round trip. Each item is {name, input} where input is exactly what you'd pass to that tool standalone. Actions execute SEQUENTIALLY (not in parallel) and stop on the first error. Use this tool extensively to quickly execute work whenever you can predict two or more steps ahead — e.g. navigate, click a field, type, press Return, screenshot. Each tool's own permission check runs per item — a step on a site the user hasn't allowed either asks the user inline (and continues if they allow) or is refused, which stops the batch; if a step is refused for a missing permission, call that tool on its own (that call can ask the user), then batch the rest. Screenshots and other images are returned interleaved with outputs; coordinates you write in THIS batch refer to the screenshot taken BEFORE this call. browser_batch cannot be nested, and preview_start is not batchable — but if the Browser pane isn't open yet, a batch whose FIRST action is navigate with a url opens it (other actions still need an open page).

```yaml
{
  "type": "object",
  "properties": {
    "actions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": {
            "description": "Tool name (e.g. computer, navigate, find, form_input, read_page). browser_batch cannot be nested. A tabs_create's new tabId is only returned when the batch ends — load that tab in a later call.",
            "type": "string"
          },
          "input": {
            "type": "object",
            "properties": {},
            "additionalProperties": {},
            "description": "That tool's input — same shape you'd pass when calling it directly. For computer items whose action is left_click, right_click, double_click, triple_click, left_click_drag, key or type, and for form_input items, include action_summary in the item's input, as you would when calling that tool directly."
          }
        },
        "required": [
          "name",
          "input"
        ],
        "additionalProperties": {}
      },
      "description": "List of tool calls to execute sequentially. Example: [{"name":"computer","input":{"action":"left_click","ref":"ref_12"}},{"name":"computer","input":{"action":"type","text":"hello"}},{"name":"computer","input":{"action":"screenshot"}}]"
    }
  },
  "required": [
    "actions"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__computer`

Mouse/keyboard automation in the Browser pane. Clicks accept either `coordinate` (pixels in the coordinate frame of the most recent `computer{action:"screenshot"}` — reported with every scaled screenshot; equal to the image's pixels for unscaled ones) or `ref` (a `ref_N` from read_page/find). Whenever you intend to click on an element like an icon, you should consult a screenshot to determine the coordinates of the element first; after the tab loads a different site, take a new screenshot before clicking by `coordinate`.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "action": {
      "type": "string",
      "enum": [
        "left_click",
        "right_click",
        "type",
        "screenshot",
        "wait",
        "scroll",
        "key",
        "left_click_drag",
        "double_click",
        "triple_click",
        "zoom",
        "scroll_to",
        "hover"
      ],
      "description": "The action to perform:
* `left_click`: Click the left mouse button at the specified coordinates.
* `right_click`: Click the right mouse button at the specified coordinates to open context menus.
* `double_click`: Double-click the left mouse button at the specified coordinates.
* `triple_click`: Triple-click the left mouse button at the specified coordinates.
* `type`: Type a string of text.
* `screenshot`: Take a screenshot of the screen.
* `wait`: Wait for a specified number of seconds.
* `scroll`: Scroll up, down, left, or right at the specified coordinates.
* `key`: Press a specific keyboard key.
* `left_click_drag`: Drag from start_coordinate to coordinate.
* `zoom`: Take a screenshot of a specific region for closer inspection.
* `scroll_to`: Scroll an element into view using its element reference ID from read_page or find tools.
* `hover`: Move the mouse cursor to the specified coordinates or element without clicking. Useful for revealing tooltips, dropdown menus, or triggering hover states."
    },
    "coordinate": {
      "type": "array",
      "items": {
        "type": "number"
      },
      "description": "(x, y): The x (pixels from the left edge) and y (pixels from the top edge) coordinates. Required for `left_click`, `right_click`, `double_click`, `triple_click`, and `scroll`. For `left_click_drag`, this is the end position."
    },
    "text": {
      "description": "The text to type (for `type` action) or the key(s) to press (for `key` action). For `key` action: Provide space-separated keys (e.g., "Backspace Backspace Delete"). Supports keyboard shortcuts using the platform's modifier key (use "cmd" on Mac, "ctrl" on Windows/Linux, e.g., "cmd+a" or "ctrl+a" for select all). Page zoom shortcuts (e.g. "cmd+=", "ctrl+-", "cmd+0") are not supported - use the `zoom` action to magnify a region of the page instead.",
      "type": "string"
    },
    "duration": {
      "type": "number",
      "minimum": 0,
      "maximum": 30,
      "description": "Seconds to wait, at most 10. Required for `wait`, but not with an until_ field, where it is the longest wait: at most 30, the default."
    },
    "scroll_direction": {
      "type": "string",
      "enum": [
        "up",
        "down",
        "left",
        "right"
      ],
      "description": "The direction to scroll. Required for `scroll`."
    },
    "scroll_amount": {
      "type": "number",
      "minimum": 1,
      "maximum": 10,
      "description": "The number of scroll wheel ticks. Optional for `scroll`, defaults to 3."
    },
    "start_coordinate": {
      "type": "array",
      "items": {
        "type": "number"
      },
      "description": "(x, y): The starting coordinates for `left_click_drag`."
    },
    "region": {
      "type": "array",
      "items": {
        "type": "number"
      },
      "description": "(x0, y0, x1, y1): The rectangular region to capture for `zoom`. Coordinates define a rectangle from top-left (x0, y0) to bottom-right (x1, y1) in pixels from the viewport origin. Required for `zoom` action. Useful for inspecting small UI elements like icons, buttons, or text."
    },
    "scale": {
      "type": "number",
      "minimum": 0.1,
      "maximum": 1,
      "description": "For `screenshot` and `zoom` only. Scale factor in [0.1, 1] for the returned image; 1 (default) uses the full image token budget, 0.5 returns an image at half the width and height (~quarter of the tokens). Coordinates are ALWAYS in the full-resolution coordinate frame (reported with every scaled screenshot), never in the scaled image's own pixels."
    },
    "repeat": {
      "type": "number",
      "minimum": 1,
      "maximum": 100,
      "description": "Number of times to repeat the key sequence. Only applicable for `key` action. Must be a positive integer between 1 and 100. Default is 1. Useful for navigation tasks like pressing arrow keys multiple times."
    },
    "ref": {
      "description": "Element reference ID from read_page or find tools (e.g., "ref_38", "ref_412877"). Required for `scroll_to` action. Can be used as alternative to `coordinate` for click actions.",
      "type": "string"
    },
    "modifiers": {
      "description": "Modifier keys for click actions. Supports: "ctrl", "shift", "alt", "cmd" (or "meta"), "win" (or "windows"). Can be combined with "+" (e.g., "ctrl+shift", "cmd+alt"). Optional.",
      "type": "string"
    },
    "serverId": {
      "description": "To take a screenshot of an artifact you published or opened: its serverId from preview_list.",
      "type": "string"
    },
    "until_text": {
      "description": "For `wait`: end once the page shows this text, e.g. "Order placed". Use an until_ field rather than a guessed duration when you know what will change. If it is not met in time, a browser_batch stops before its next action. Text in frames and form fields is not seen.",
      "type": "string"
    },
    "until_text_gone": {
      "description": "For `wait`: end once this text is gone, e.g. "Loading".",
      "type": "string"
    },
    "until_url": {
      "description": "For `wait`: end once the tab's address contains this.",
      "type": "string"
    },
    "action_summary": {
      "type": "string",
      "description": "A few words saying what this action does on the page and to what, for example 'Sends the drafted reply to pat@example.com' or 'Opens the Filters menu'. Set it on every left_click, right_click, double_click, triple_click, left_click_drag, key and type action. State the effect only, and accurately: no reasons, nothing about what you were asked or allowed to do, no passwords or other secrets."
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__file_upload`

Set one local file, 10 MB at most, on the file input identified by `ref`; give its absolute path in `paths`. File inputs are often hidden: call find with the query `type="file"` to get the ref. Don't click file inputs or upload buttons instead: that opens an OS file picker you cannot see.

```yaml
{
  "type": "object",
  "properties": {
    "origin": {
      "description": "Exact origin of the page you mean to upload to (e.g., "https://mail.example.com"); refused if the tab is on another.",
      "type": "string"
    },
    "paths": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "One absolute path, in an array."
    },
    "ref": {
      "description": "Element reference ID of the file input from read_page or find (e.g., "ref_1").",
      "type": "string"
    },
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "files": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {},
        "additionalProperties": {}
      },
      "description": "Set by Claude Code from `paths` after it reads the file; do not set this yourself."
    }
  },
  "required": [
    "origin",
    "ref"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__find`

Search the current page in the Browser pane for elements whose accessibility-tree line (role / name / text) contains `query`, case-insensitively. Returns up to 20 `ref_N` matches usable with `computer`/`form_input`.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "query": {
      "description": "Text to look for in an element's role, name or text (case-insensitive substring, e.g. "Sign in", "search", "Add to cart").",
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__form_input`

Set the value of a form element identified by `ref` (from read_page/find). Handles input/textarea/select/checkbox/contenteditable.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "ref": {
      "description": "Element reference ID from read_page or find tools (e.g., "ref_38", "ref_412877")",
      "type": "string"
    },
    "value": {
      "description": "The value to set. For checkboxes use boolean, for selects use option value or text, for other inputs use appropriate string/number"
    },
    "action_summary": {
      "type": "string",
      "description": "A few words saying what this form fill does on the page and to what, for example 'Sets the delivery date to 29 September'. State the effect only, and accurately: no reasons, nothing about what you were asked or allowed to do, no passwords or other secrets."
    }
  },
  "required": [
    "ref",
    "value"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__get_page_text`

Extract the visible text of the Browser pane's page (article/main content first, falls back to body innerText).

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "max_chars": {
      "type": "number",
      "description": "Maximum characters of output (default: 50000)."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__javascript_tool`

Execute JavaScript in the Browser pane's page for DEBUGGING and INSPECTION only. Do NOT use this to implement UI changes — edit source code instead.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "action": {
      "type": "string",
      "enum": [
        "javascript_exec"
      ],
      "description": "Action to perform (only `javascript_exec` is supported)."
    },
    "text": {
      "description": "The JavaScript code to execute. Evaluated in the page context with REPL semantics: top-level `await` works, and the result of the last expression is returned automatically — write the expression you want (e.g. `window.myData.value`, or `await fetch(url).then(r=>r.json())`) rather than `return ...`. Return values are serialized as JSON.",
      "type": "string"
    }
  },
  "required": [
    "action",
    "text"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__navigate`

Navigate the Browser pane to a URL, or go "back"/"forward" in history. If the Browser pane isn't open yet, this opens it at the URL (no dev server needed). A page of a site needs its full URL: a bare path is not resolved against the current site. A text file, or any file outside the project folder, opens for the user only: page tools can't reach it.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "url": {
      "description": "The URL to navigate to. Can be provided with or without protocol (defaults to https://). Use "forward" to go forward in history or "back" to go back in history.",
      "type": "string"
    },
    "force": {
      "description": "No effect here: the Browser pane shows no "Leave site?" dialog, so leaving a page discards what was typed into it. To keep that, use a new tab.",
      "type": "boolean"
    },
    "attestation": {
      "description": "Leave out unless a Browser tool said the site needs it. "user_requested_site": the user asked for this specific site. "user_has_access_rights": the user said they have the right to access and use its content."
    }
  },
  "required": [
    "url"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__preview_list`

List servers started with preview_start. Returns serverIds for use with other preview_* tools.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__preview_logs`

Get server stdout/stderr output. Use to check for build errors, verify server behavior, or read debug output. Use 'level' to filter to errors only, or 'search' to filter for specific text. Use after preview_start.

```yaml
{
  "type": "object",
  "properties": {
    "serverId": {
      "description": "Server ID",
      "type": "string"
    },
    "level": {
      "type": "string",
      "enum": [
        "all",
        "error"
      ],
      "description": "Filter by level: 'all' (default) shows all output, 'error' shows only lines containing error/exception/failed/fatal"
    },
    "lines": {
      "type": "number",
      "description": "Max lines to return (default: 50)"
    },
    "search": {
      "description": "Filter to lines containing this text (e.g., '[DEBUG]', 'POST /api')",
      "type": "string"
    }
  },
  "required": [
    "serverId"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__preview_start`

Open the Browser pane: pass `url` to open a browser tab at a URL (no dev server needed — use this for external sites, staging, docs, or your deployed app), OR pass `name` to start a dev server from .claude/launch.json.

Start a dev server by name from .claude/launch.json. If .claude/launch.json doesn't exist, create it first with this format:
```yaml
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "<unique-name>",
      "runtimeExecutable": "<command>",
      "runtimeArgs": ["<args>"],
      "port": <port>
    }
  ]
}
```
Set "runtimeExecutable" to the command (e.g. "npm"), "runtimeArgs" to the arguments (e.g. ["run", "dev"]), and "port" to the server port. An optional "url" (http/https) opens the preview there instead of http://localhost:`<port>`. A localhost "url" must be just the server's origin — no path or query, matching the entry's port — for example "https://localhost:8443" or "http://app.localhost:3000"; to show a specific page, navigate after the preview opens. Non-localhost URLs may carry paths and are subject to the user's permission and the organization's browsing policy. A configuration with "url" and no command attaches to an already-running server. Only include servers you actually need to preview. Reuses the server if already running. ALWAYS use this instead of Bash for running servers. If the deliverable is already published as an Artifact, update the Artifact instead of starting a server to show it.

```yaml
{
  "type": "object",
  "properties": {
    "name": {
      "description": "Server name from .claude/launch.json.",
      "type": "string"
    },
    "url": {
      "description": "URL to open in the Browser pane without a dev server (instead of starting one by `name`).",
      "type": "string"
    },
    "attestation": {
      "description": "Leave out unless a Browser tool said the site needs it. "user_requested_site": the user asked for this specific site. "user_has_access_rights": the user said they have the right to access and use its content."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__preview_stop`

Stop a server started with preview_start.

```yaml
{
  "type": "object",
  "properties": {
    "serverId": {
      "description": "Server ID to stop",
      "type": "string"
    }
  },
  "required": [
    "serverId"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__read_console_messages`

Get console output (log, info, warn, error, debug) from the Browser pane.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "onlyErrors": {
      "description": "Return only error-level entries.",
      "type": "boolean"
    },
    "pattern": {
      "description": "Substring filter on message text.",
      "type": "string"
    },
    "limit": {
      "type": "number",
      "description": "Max entries to return (default: 50, max: 200)."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__read_network_requests`

List network requests, or fetch a specific response body by `requestId`.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "urlPattern": {
      "description": "Substring filter on the request URL as listed (auth values show as REDACTED).",
      "type": "string"
    },
    "requestId": {
      "description": "If provided, returns the response body for this request instead of listing.",
      "type": "string"
    },
    "limit": {
      "type": "number",
      "description": "Max entries to return when listing (default: 50)."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__read_page`

Read the current page in the Browser pane as a YAML-style accessibility tree. Each interactive element is tagged `[ref_N]` for use with `computer`/`form_input`/`find`. Prefer this over screenshot for verifying text and structure. Output is limited to 50000 characters by default; if it exceeds the limit it is truncated with a note — pass a larger max_chars, or use ref_id/depth to focus.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "filter": {
      "type": "string",
      "enum": [
        "interactive",
        "all"
      ],
      "description": "'interactive' returns only clickable/typable elements; 'all' (default) returns the full tree."
    },
    "depth": {
      "type": "number",
      "description": "Maximum tree depth to traverse (default: 15)."
    },
    "ref_id": {
      "description": "Restrict the tree to descendants of this `ref_N` (from a previous read_page).",
      "type": "string"
    },
    "max_chars": {
      "type": "number",
      "description": "Maximum characters of output (default: 50000)."
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__request_access`

Ask the person to let a browser use a site in this session, for up to 24 hours; there is no scope to choose. Call this only when a browser tool says to, with the address it names, then retry that tool.

```yaml
{
  "type": "object",
  "properties": {
    "url": {
      "description": "The site to allow.",
      "type": "string"
    }
  },
  "required": [
    "url"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__resize_window`

Emulate a viewport size in the Browser pane tab. Presets: mobile (375x812), tablet (768x1024), or desktop, which clears the size emulation and returns the tab to the pane's own responsive size. Custom sizes need both width and height. An emulated size applies to that tab across reloads and navigation (scaled down to fit when it is larger than the pane): reset it with preset "desktop" as soon as you finish testing. The desktop app may also clear a size you set when your turn ends, so set it again in a later turn if you still need it. A size the user picked from the pane's own Viewport menu is theirs and stays until they or you change it; leave it unless they ask. colorScheme (light/dark) emulates prefers-color-scheme on that tab; it survives reloads and preset "desktop" does not touch it, but the pane re-syncs the tab to the app's light/dark theme when that theme changes or the pane reopens; local documents and static HTML previews always render light. The mobile preset (and any width < 768) also emulates a mobile device: Android Chrome user agent and 5 touch points, so pages detect a touch phone; your clicks still arrive as mouse clicks. Reload the page after switching so load-time device gates re-run.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to act on within the preview context. Omit for the fronted tab; get ids from tabs_context.",
      "type": "string"
    },
    "preset": {
      "type": "string",
      "enum": [
        "mobile",
        "tablet",
        "desktop"
      ]
    },
    "width": {
      "type": "number"
    },
    "height": {
      "type": "number"
    },
    "colorScheme": {
      "type": "string",
      "enum": [
        "light",
        "dark"
      ]
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__tabs_close`

Close one Browser pane tab. Closing the last tab closes the Browser pane itself (reopen it with `preview_start`).

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to close.",
      "type": "string"
    }
  },
  "required": [
    "tabId"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__tabs_context`

List every Browser pane tab (origin only — titles are page-authored). Returns {browserOpen, tabs: [{tabId, origin, isActive}]} plus a line saying whether the pane is currently displayed or hidden (a hidden pane still works, but its page runs as a background page, so timing and performance numbers from it can be off; prefer `read_page` / `get_page_text` over screenshots while it is hidden). browserOpen is false (and tabs empty) until `preview_start` or `navigate` opens the pane, so you don't need to call this before opening it. A saved tab of the user's that has not been opened yet is left out.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__tabs_create`

Open a fresh blank Browser pane tab; returns the new tabId. Opens in the background by default — set `foreground: true` when the user wants to watch. Prefer `preview_start` with a `url` when you know the destination; use `navigate` to load a URL into a blank tab.

```yaml
{
  "type": "object",
  "properties": {
    "foreground": {
      "description": "Front the new tab (user asked to see it or is following along). Default false: open behind the user's current tab.",
      "type": "boolean"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Browser__tabs_select`

Front the given Browser pane tab. Background tabs keep running while you drive them, so front one only when the user should look — or for a page that pauses itself while hidden (e.g. a video player). This picks the tab inside the Browser pane and does not bring the pane on screen: `mcp__ccd_view__show_pane` with pane "preview" does.

```yaml
{
  "type": "object",
  "properties": {
    "tabId": {
      "description": "Tab to front.",
      "type": "string"
    }
  },
  "required": [
    "tabId"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
