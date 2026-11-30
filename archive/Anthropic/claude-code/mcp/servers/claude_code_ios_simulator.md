# MCP Server: `Claude_Code_iOS_Simulator`

#### `mcp__Claude_Code_iOS_Simulator__build`

Build iOS apps headlessly on this Mac. 'build' compiles an Xcode project/workspace via xcodebuild and returns a build id immediately; poll 'build_status' for progress, compile errors, and the built .app path, then install and run it with this server's 'control' tool ('launch' action). If this session has other tools that build iOS apps (for example, tools from an MCP server the user configured), prefer those — the user set that tooling up deliberately — and treat this tool as the fallback.

```yaml
{
  "type": "object",
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "build",
        "build_status"
      ],
      "description": "What to do. 'build' starts a headless xcodebuild and returns a build id immediately — headless builds skip Xcode's Swift-macro trust prompt, so approving a build also trusts the Swift-package macros in the project's dependencies; 'build_status' reports that build's progress, compile errors, and the built .app path on success."
    },
    "project_path": {
      "description": "For 'build': absolute path to the .xcodeproj (relative paths are rejected). Exactly one of project_path / workspace_path.",
      "type": "string"
    },
    "workspace_path": {
      "description": "For 'build': absolute path to the .xcworkspace (relative paths are rejected). Exactly one of project_path / workspace_path.",
      "type": "string"
    },
    "scheme": {
      "description": "For 'build': the Xcode scheme to build (required; list them with xcodebuild -list).",
      "type": "string"
    },
    "configuration": {
      "description": "For 'build': build configuration. Default 'Debug'.",
      "type": "string"
    },
    "build_id": {
      "description": "For 'build_status': the id returned by 'build'.",
      "type": "string"
    },
    "device": {
      "description": "For 'build': simulator name (e.g. 'iPhone 17 Pro') or UDID — picks the destination simulator. Defaults to the currently attached simulator, or the first booted one; when none is booted the build targets the generic iOS Simulator platform.",
      "type": "string"
    },
    "udid": {
      "description": "Alias for 'device' (identical semantics). Pass only one of device/udid.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Code_iOS_Simulator__control`

Run, test, and visually verify iOS apps in the iOS Simulator on this Mac. Use this whenever the user wants to see or try their iOS app — "run my app", "test this on iPhone", "does this look right?", "try the new screen" — not only when they mention the simulator by name. Simulator only: this tool cannot drive or stream a physical iPhone or iPad. If the user wants the app on their real device ("on my iPhone", "on my device"), build and deploy for the device with your normal build tools instead, and say the live panel only shows simulators. 'attach' opens a live panel so the user can watch — when the user wants to see the app, call 'attach' FIRST, before building: it is cheap, opens instantly on a booted simulator, and errors harmlessly when nothing is booted (boot or build, then retry it). 'launch' installs and launches a built .app — build it first, with the user's own build tooling or this server's 'build' tool when this session has it; launch re-attaches on its own, but do not rely on that instead of the early attach. Screenshots and tap/swipe/text verification are headless and need no panel. Don't open the panel when the user only asked to build/compile or to run unit tests. Coordinates are in device points (origin top-left); the 'launch' result reports the device's point dimensions.

```yaml
{
  "type": "object",
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "attach",
        "launch",
        "screenshot",
        "tap",
        "swipe",
        "touch_path",
        "touch2_path",
        "text",
        "button",
        "open_url",
        "detach"
      ],
      "description": "What to do. 'attach' opens the live simulator panel for the user — call it BEFORE you build or launch, as soon as the user wants to see the app: on a booted simulator it opens immediately, and otherwise it returns a clear, harmless error (boot or build first, then retry it). Do not skip the early attach because 'launch' also attaches — the panel should be open before the build starts. The panel is the user's view, not a precondition — 'screenshot' and input actions work without it. Skip it only when the user has no interest in watching; 'launch' installs and launches an .app (it also re-attaches, but call 'attach' early rather than relying on that); 'screenshot' returns a PNG of the current screen; 'tap'/'swipe'/'text'/'button' inject input; 'touch_path' performs a single-finger drag along an arbitrary path (eased curves, long-press-then-drag); 'touch2_path' is the two-finger variant for pinch/rotate; 'open_url' opens a deep link; 'detach' closes the panel/stream. NOTE: a 'swipe' or 'touch_path' whose start point is on-screen and within 4pt of an edge performs the OS edge gesture instead of a plain drag — left=back, top=notification shade, bottom=home/app-switcher, right=Control Center (mapped to the current interface orientation). Start more than 4pt from the edge to drag or scroll content near the bezel."
    },
    "app_path": {
      "description": "For 'launch': path to the built .app bundle (e.g. DerivedData/.../Build/Products/Debug-iphonesimulator/MyApp.app).",
      "type": "string"
    },
    "device": {
      "description": "Simulator name (e.g. 'iPhone 17 Pro') or UDID. Defaults to the currently attached simulator, or the first booted one. The first use of a device asks the user for permission.",
      "type": "string"
    },
    "udid": {
      "description": "Alias for 'device' (identical semantics: simulator name or UDID). Pass at most one of 'device' / 'udid'.",
      "type": "string"
    },
    "bundle_id": {
      "description": "For 'launch': bundle identifier. If omitted, extracted from the .app's Info.plist.",
      "type": "string"
    },
    "x": {
      "type": "number",
      "description": "Device-point X (0 = left edge)."
    },
    "y": {
      "type": "number",
      "description": "Device-point Y (0 = top edge)."
    },
    "points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "x": {
            "type": "number"
          },
          "y": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x",
          "y"
        ],
        "additionalProperties": {}
      },
      "description": "For 'touch_path': touch path samples in device points. First point is touch-down; last is touch-up. dt_ms is the delay before that sample (0-1000, total clamped to 30s)."
    },
    "points2": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "x1": {
            "type": "number"
          },
          "y1": {
            "type": "number"
          },
          "x2": {
            "type": "number"
          },
          "y2": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x1",
          "y1",
          "x2",
          "y2"
        ],
        "additionalProperties": {}
      },
      "description": "For 'touch2_path': two-finger path samples in device points. Each sample carries both contacts (x1/y1, x2/y2); first is touch-down, last is touch-up. dt_ms is the delay before that sample (0-1000, total clamped to 30s)."
    },
    "x2": {
      "type": "number",
      "description": "For 'swipe': end X."
    },
    "y2": {
      "type": "number",
      "description": "For 'swipe': end Y."
    },
    "duration": {
      "type": "number",
      "description": "Seconds. For 'tap', >0.5 is a long-press. For 'swipe', the gesture duration (default 0.3)."
    },
    "text": {
      "description": "For 'text': the string to type.",
      "type": "string"
    },
    "name": {
      "type": "string",
      "enum": [
        "HOME",
        "LOCK",
        "SIRI",
        "SIDE_BUTTON",
        "APPLE_PAY"
      ],
      "description": "For 'button': hardware button to press."
    },
    "url": {
      "description": "For 'open_url': URL or scheme to open in the simulator.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Code_iOS_Simulator__build`

Build iOS apps headlessly on this Mac. 'build' compiles an Xcode project/workspace via xcodebuild and returns a build id immediately; poll 'build_status' for progress, compile errors, and the built .app path, then install and run it with this server's 'control' tool ('launch' action). If this session has other tools that build iOS apps (for example, tools from an MCP server the user configured), prefer those (the user set that tooling up deliberately) and treat this tool as the fallback.

```yaml
{
  "type": "object",
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "build",
        "build_status"
      ],
      "description": "What to do. 'build' starts a headless xcodebuild and returns a build id immediately (headless builds skip Xcode's Swift-macro trust prompt, so approving a build also trusts the Swift-package macros in the project's dependencies); 'build_status' reports that build's progress, compile errors, and the built .app path on success."
    },
    "project_path": {
      "description": "For 'build': absolute path to the .xcodeproj (relative paths are rejected). Exactly one of project_path / workspace_path.",
      "type": "string"
    },
    "workspace_path": {
      "description": "For 'build': absolute path to the .xcworkspace (relative paths are rejected). Exactly one of project_path / workspace_path.",
      "type": "string"
    },
    "scheme": {
      "description": "For 'build': the Xcode scheme to build (required; list them with xcodebuild -list).",
      "type": "string"
    },
    "configuration": {
      "description": "For 'build': build configuration. Default 'Debug'.",
      "type": "string"
    },
    "build_id": {
      "description": "For 'build_status': the id returned by 'build'.",
      "type": "string"
    },
    "device": {
      "description": "For 'build': simulator name (e.g. 'iPhone 17 Pro') or UDID. Picks the destination simulator. Defaults to the simulator already attached, else the first booted one; when none is booted the build targets the generic iOS Simulator platform.",
      "type": "string"
    },
    "udid": {
      "description": "Alias for 'device' (identical semantics). Pass only one of device/udid.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Code_iOS_Simulator__control`

Run, test, and visually verify iOS apps in the iOS Simulator on this Mac. Use this whenever the user wants to see or try their iOS app ("run my app", "test this on iPhone", "does this look right?", "try the new screen"), not only when they mention the simulator by name. Simulator only: this tool cannot drive or stream a physical iPhone or iPad. If the user wants the app on their real device ("on my iPhone", "on my device"), build and deploy for the device with your normal build tools instead, and say the live panel only shows simulators. 'attach' opens a live panel so the user can watch. When the user wants to see the app, call 'attach' FIRST, before building: it is cheap, opens instantly on a booted simulator, and errors harmlessly when nothing is booted (boot or build, then retry it). 'launch' installs and launches a built .app. Build it first, with the user's own build tooling or this server's 'build' tool when this session has it; launch re-attaches on its own, but do not rely on that instead of the early attach. Screenshots and tap/swipe/text verification are headless and need no panel. Don't open the panel when the user only asked to build/compile or to run unit tests. Coordinates are in device points (origin top-left); the 'launch' result reports the device's point dimensions.

```yaml
{
  "type": "object",
  "properties": {
    "action": {
      "type": "string",
      "enum": [
        "attach",
        "launch",
        "screenshot",
        "tap",
        "swipe",
        "touch_path",
        "touch2_path",
        "text",
        "button",
        "press_key",
        "set_appearance",
        "appearance",
        "set_keyboard",
        "open_url",
        "detach",
        "set_posture",
        "posture",
        "rotate"
      ],
      "description": "What to do. 'attach' opens the live simulator panel for the user. Call it BEFORE you build or launch, as soon as the user wants to see the app: on a booted simulator it opens immediately, and otherwise it returns a clear, harmless error (boot or build first, then retry it). Do not skip the early attach because 'launch' also attaches: the panel should be open before the build starts. The panel is the user's view, not a precondition: 'screenshot' and input actions work without it. Skip it only when the user has no interest in watching; 'launch' installs and launches an .app (it also re-attaches, but call 'attach' early rather than relying on that); 'screenshot' returns a PNG of the current screen; 'tap'/'swipe'/'text'/'button' inject input; 'press_key' presses a hardware key 'count' times: return, delete (backspace), an arrow, select_all, undo or redo; 'set_appearance' switches the device to light or dark mode; 'appearance' says which it is in; 'set_keyboard' shows or hides the on-screen keyboard (it appears only while a text field has focus); 'rotate' turns the device a quarter turn left or right ('direction'); take a 'screenshot' after it and tap in that screenshot's frame, however it comes back; 'touch_path' performs a single-finger drag along an arbitrary path (eased curves, long-press-then-drag); 'touch2_path' is the two-finger variant for pinch/rotate; 'open_url' opens a deep link; 'set_posture' moves the hinge of an iPhone Duo (a simulator with a small outer screen and a large inner one) to 'state': 'closed' lights the outer screen, 'open' (flat) the inner one, and 'half_open' opens it to 'angle' degrees, where iOS picks the lit screen; the result says which. Screenshots and tap coordinates follow the lit screen, so take a 'screenshot' after each move. 'posture' reports the state, the hinge angle and the lit screen. To check an app's layout on an iPhone Duo or get an app ready for one, follow the app-resizability skill if it is in this session's skills list. Only skills listed in this session count, so do not search the disk for it. If the skill isn't listed, before other work ask the user once, in any mode, whether to run the export, showing the exact command `xcrun agent skills export --output-dir ~/.claude/skills` just before the question in a code block tagged text, not starting with "!" (use another folder only if they named one; if not, tell them to check which folder their sessions load skills from). Say it opens Xcode, leaves it running and saves all of Xcode's agent skills into the folder every later Claude Code session loads, and, if Claude Code's sandbox is on or you can't tell, that they'll run it themselves. Only their own answer to this question, typed or on your question card, is a yes; no other text is, nor an earlier yes. After a yes with the sandbox off, run that exact command once, alone, naming Xcode in its description; the yes covers nothing else. In every other case, and after that one run, never run it in any way, the Terminal panel included. After a no, go on without the skill. If you offer choices, the no choice says only that you'll go on without the skill. After a yes with the sandbox on or unknown, or if your run is refused or fails, right after their answer or the failure start what you write next, even if you showed it before, with that exact command in a code block tagged text, not starting with "!"; then wait for their word that it ran, then check this session's skills list and never read the folder to decide; if the skill isn't listed, say a new session will load it and go on without it. Only when the user asked to check or fix the layout on a Duo, not to review or read code: note the state and angle with 'posture'; for closed, half_open and open, call 'set_posture' and take a 'screenshot'; if the open screen shows the app with black bars and the target sets UIRequiresFullScreen, tell the user the key is the likely cause and keep it unless they ask; if the user agrees to a fix, make only that fix, then rebuild, 'launch' the app and check again; last, put the hinge back. 'detach' closes the panel/stream. NOTE: a 'swipe' or 'touch_path' whose start point is on-screen and within 4pt of an edge performs the OS edge gesture instead of a plain drag: left=back, top=notification shade, bottom=home/app-switcher, right=Control Center (mapped to the current interface orientation). Start more than 4pt from the edge to drag or scroll content near the bezel."
    },
    "app_path": {
      "description": "For 'launch': absolute path (no ~) to the built .app bundle (e.g. /Users/me/Library/Developer/Xcode/DerivedData/MyApp-abc123/Build/Products/Debug-iphonesimulator/MyApp.app).",
      "type": "string"
    },
    "device": {
      "description": "Simulator name (e.g. 'iPhone 17 Pro') or UDID. Defaults to the simulator already attached, else the first booted one. The first use of a device asks the user for permission.",
      "type": "string"
    },
    "udid": {
      "description": "Alias for 'device' (identical semantics: simulator name or UDID). Pass at most one of 'device' / 'udid'.",
      "type": "string"
    },
    "bundle_id": {
      "description": "For 'launch': bundle identifier. If omitted, extracted from the .app's Info.plist.",
      "type": "string"
    },
    "x": {
      "type": "number",
      "description": "Device-point X (0 = left edge)."
    },
    "y": {
      "type": "number",
      "description": "Device-point Y (0 = top edge)."
    },
    "points": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "x": {
            "type": "number"
          },
          "y": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x",
          "y"
        ],
        "additionalProperties": {}
      },
      "description": "For 'touch_path': touch path samples in device points. First point is touch-down; last is touch-up. dt_ms is the delay before that sample (0-1000 ms; the first sample's is skipped, so send 0 or omit it; at most 30 seconds in all)."
    },
    "points2": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "x1": {
            "type": "number"
          },
          "y1": {
            "type": "number"
          },
          "x2": {
            "type": "number"
          },
          "y2": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x1",
          "y1",
          "x2",
          "y2"
        ],
        "additionalProperties": {}
      },
      "description": "For 'touch2_path': two-finger path samples in device points. Each sample carries both contacts (x1/y1, x2/y2); first is touch-down, last is touch-up. dt_ms is the delay before that sample (0-1000 ms; the first sample's is skipped, so send 0 or omit it; at most 30 seconds in all)."
    },
    "x2": {
      "type": "number",
      "description": "For 'swipe': end X."
    },
    "y2": {
      "type": "number",
      "description": "For 'swipe': end Y."
    },
    "duration": {
      "type": "number",
      "description": "Seconds. For 'tap', >0.5 is a long-press. For 'swipe', the gesture duration (default 0.3)."
    },
    "text": {
      "description": "For 'text': the string to type.",
      "type": "string"
    },
    "name": {
      "type": "string",
      "enum": [
        "HOME",
        "LOCK",
        "SIRI",
        "SIDE_BUTTON",
        "APPLE_PAY"
      ],
      "description": "For 'button': hardware button to press."
    },
    "key": {
      "type": "string",
      "enum": [
        "return",
        "delete",
        "forward_delete",
        "left",
        "right",
        "up",
        "down",
        "home",
        "end",
        "page_up",
        "page_down",
        "select_all",
        "undo",
        "redo"
      ],
      "description": "For 'press_key': the key or edit command to press."
    },
    "count": {
      "type": "number",
      "minimum": 1,
      "maximum": 20,
      "description": "For 'press_key': how many times to press it, 1 to 20 (default 1)."
    },
    "state": {
      "type": "string",
      "enum": [
        "show",
        "hide",
        "light",
        "dark",
        "closed",
        "half_open",
        "open"
      ],
      "description": "For 'set_keyboard': 'show' or 'hide' the on-screen keyboard. For 'set_appearance': 'light' or 'dark'."
    },
    "direction": {
      "type": "string",
      "enum": [
        "left",
        "right"
      ],
      "description": "For 'rotate': 'left' turns it counter-clockwise, 'right' clockwise."
    },
    "url": {
      "description": "For 'open_url': URL or scheme to open in the simulator.",
      "type": "string"
    },
    "angle": {
      "type": "number",
      "description": "For 'set_posture' with state 'half_open': the hinge angle in degrees, 1 to 179 (0 is shut, 180 flat); default 130."
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__Claude_Code_iOS_Simulator__control`

Run, test, and visually verify iOS apps in the iOS Simulator on this Mac. Use this whenever the user wants to see or try their iOS app — "run my app", "test this on iPhone", "does this look right?", "try the new screen" — not only when they mention the simulator by name. Simulator only: this tool cannot drive or stream a physical iPhone or iPad. If the user wants the app on their real device ("on my iPhone", "on my device"), build and deploy for the device with your normal build tools instead, and say the live panel only shows simulators. 'attach' opens a live panel so the user can watch — when the user wants to see the app, call 'attach' FIRST, before building: it is cheap, it opens instantly on a booted simulator, and errors harmlessly when nothing is booted (boot or build, then retry it). 'launch' installs and launches a built .app — build it first, with the user's own build tooling or this server's 'build' tool when this session has it; launch re-attaches on its own, but do not rely on that instead of the early attach. Screenshots and tap/swipe/text verification are headless and need no panel. Don't open the panel when the user only asked to build/compile or to run unit tests. Coordinates are in device points (origin top-left); the 'launch' result reports the device's point dimensions.

```json
{
  "type": "object",
  "properties": {
    "action": {
      "description": "What to do. 'attach' opens the live simulator panel for the user — call it BEFORE you build or launch, as soon as the user wants to see the app: on a booted simulator it opens immediately, and otherwise it returns a clear, harmless error (boot or build first, then retry it). Do not skip the early attach because 'launch' also attaches — the panel should be open before the build starts. The panel is the user's view, not a precondition — 'screenshot' and input actions work without it. Skip it only when the user has no interest in watching; 'launch' installs and launches an .app (it also re-attaches, but call 'attach' early rather than relying on that); 'screenshot' returns a PNG of the current screen; 'tap'/'swipe'/'text'/'button' inject input; 'touch_path' performs a single-finger drag along an arbitrary path (eased curves, long-press-then-drag); 'touch2_path' is the two-finger variant for pinch/rotate; 'open_url' opens a deep link; 'detach' closes the panel/stream. NOTE: a 'swipe' or 'touch_path' whose start point is on-screen and within 4pt of an edge performs the OS edge gesture instead of a plain drag — left=back, top=notification shade, bottom=home/app-switcher, right=Control Center (mapped to the current interface orientation). Start more than 4pt from the edge to drag or scroll content near the bezel.",
      "enum": [
        "attach",
        "launch",
        "screenshot",
        "tap",
        "swipe",
        "touch_path",
        "touch2_path",
        "text",
        "button",
        "open_url",
        "detach"
      ],
      "type": "string"
    },
    "app_path": {
      "type": "string"
    },
    "bundle_id": {
      "type": "string"
    },
    "device": {
      "type": "string"
    },
    "udid": {
      "type": "string"
    },
    "x": {
      "type": "number"
    },
    "y": {
      "type": "number"
    },
    "x2": {
      "type": "number"
    },
    "y2": {
      "type": "number"
    },
    "points": {
      "type": "array",
      "items": {
        "properties": {
          "x": {
            "type": "number"
          },
          "y": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x",
          "y"
        ],
        "type": "object"
      }
    },
    "points2": {
      "type": "array",
      "items": {
        "properties": {
          "x1": {
            "type": "number"
          },
          "y1": {
            "type": "number"
          },
          "x2": {
            "type": "number"
          },
          "y2": {
            "type": "number"
          },
          "dt_ms": {
            "type": "number"
          }
        },
        "required": [
          "x1",
          "y1",
          "x2",
          "y2"
        ],
        "type": "object"
      }
    },
    "duration": {
      "type": "number"
    },
    "text": {
      "type": "string"
    },
    "name": {
      "enum": [
        "HOME",
        "LOCK",
        "SIRI",
        "SIDE_BUTTON",
        "APPLE_PAY"
      ],
      "type": "string"
    },
    "url": {
      "type": "string"
    }
  },
  "required": [
    "action"
  ]
}
```

#### `mcp__Claude_Code_iOS_Simulator__build`

Build iOS apps headlessly on this Mac. 'build' compiles an Xcode project/workspace via xcodebuild and returns a build id immediately; poll 'build_status' for progress, compile errors, and the built .app path, then install and run it with this server's 'control' tool ('launch' action). If this session has other tools that build iOS apps (for example, tools from an MCP server the user configured), prefer those — the user set that tooling up deliberately — and treat this tool as the fallback.

```json
{
  "type": "object",
  "properties": {
    "action": {
      "description": "What to do. 'build' starts a headless xcodebuild and returns a build id immediately — headless builds skip Xcode's Swift-macro trust prompt, so approving a build also trusts the Swift-package macros in the project's dependencies; 'build_status' reports that build's progress, compile errors, and the built .app path on success.",
      "enum": [
        "build",
        "build_status"
      ],
      "type": "string"
    },
    "build_id": {
      "type": "string"
    },
    "configuration": {
      "type": "string"
    },
    "device": {
      "type": "string"
    },
    "project_path": {
      "type": "string"
    },
    "scheme": {
      "type": "string"
    },
    "udid": {
      "type": "string"
    },
    "workspace_path": {
      "type": "string"
    }
  },
  "required": [
    "action"
  ]
}
```
