# MCP Server: `Claude_Code_iOS_Simulator`

#### `mcp__Claude_Code_iOS_Simulator__build`

Build an Xcode project for a simulator: start it with 'build', then poll 'build_status'. Finish file edits first, since an edit can end a running build. If this session has other tools that build apps, such as the user's own MCP server, prefer those.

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
      "description": "'build' skips Xcode's trust prompt for Swift macros, so approving a build runs the macros of the project's package dependencies."
    },
    "project_path": {
      "type": "string"
    },
    "workspace_path": {
      "type": "string"
    },
    "scheme": {
      "description": "Required for 'build'.",
      "type": "string"
    },
    "configuration": {
      "description": "Default Debug, even if the scheme sets another.",
      "type": "string"
    },
    "build_id": {
      "type": "string"
    },
    "device": {
      "description": "Optional: a booted simulator's name or UDID. For non-iOS apps, name the device.",
      "type": "string"
    },
    "udid": {
      "description": "Same as 'device'; pass only one.",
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

Run, test and visually check iOS apps in the iOS Simulator on this Mac, whenever the user wants to see or try their app, even if they do not mention the simulator. It cannot drive a physical device ("on my iPhone", "on my phone", "on my device"): deploy with your build tools and say so.  
Call 'attach' FIRST, before building: it is cheap, opens a live panel at once so they can watch and grant access, and boots a simulator that is off, so do not boot one yourself. Send no other simulator call with it, since it may ask for access. A running app may be older than the source, so build and launch it before you judge how it looks or behaves. Just operating it (taps, typing, settings) needs no rebuild. Skip 'attach' only when they just want a build or unit tests, or want the panel closed; screenshots and input work without it, and 'detach' closes it.  
'launch' installs and starts a built .app. Build it first, with the user's own build tools (an MCP server, a script) if they have any, else mcp__Claude_Code_iOS_Simulator__build if this session lists it, else xcodebuild. 'launch' opens the panel too, but the panel should already be open while you build. Use one simulator unless asked for more. Coordinates are in the tap space that results state, from the top-left: on a simulator's own screen, the pixels of the latest screenshot, not the app's layout points. Take a 'screenshot' before the first x/y and after the device rotates or folds, or a position from an older picture is refused.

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
      "description": "Send 'screenshot' in the same reply as 'launch', 'open_url', a tap or other input: it runs after it and usually waits for the screen to stop changing, so do not sleep. If it shows no response yet, take another before repeating the action.
Taps and swipes are reported as sent, not as landed. A tap right after one that opens a sheet or alert can be lost, so look first.
A 'swipe' or 'touch_path' that starts within 3 points of any screen edge (as currently rotated) is sent as a system edge gesture, such as back from the left, notifications from the top, Control Center from the top right corner, or home from the bottom (the app switcher: a 'swipe' of 500 points over 1 s). To drag or scroll in the app, start more than 10 points in.
'set_posture' moves an iPhone Duo's hinge to 'state': closed lights the small outer screen, open the large inner one, half_open opens to 'angle'. Screenshots and taps follow the lit screen, which the result gives, so look again after each move. 'posture' reads the state and angle. After checking poses, put the hinge back as it was."
    },
    "app_path": {
      "description": "For 'launch': absolute path (no ~) to the simulator .app.",
      "type": "string"
    },
    "device": {
      "description": "A simulator's exact name or UDID. Defaults to the simulator this session already uses, else a booted one no other session is using; with several in use, always pass it. If none is booted, 'attach' boots one the user allowed (last attached, else the only one), and 'launch' does so or asks for 'attach' first; otherwise, name one. If the user declines access or does not answer, do not drive or capture it another way. For non-iOS apps, name the device.",
      "type": "string"
    },
    "udid": {
      "description": "Same as 'device'; pass only one.",
      "type": "string"
    },
    "bundle_id": {
      "description": "For 'launch': the id of the app at 'app_path'; read from it if omitted.",
      "type": "string"
    },
    "x": {
      "type": "number"
    },
    "y": {
      "type": "number"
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
      "description": "For 'touch_path', a one-finger drag: the first point touches down, the last lifts. dt_ms is the delay before a point (0 to 1000, none on the first, 30 s in all); repeat a point to hold before dragging. Points under 17 ms apart may be re-timed or dropped; a path under 33 ms in all may be re-timed."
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
      "description": "For 'touch2_path' (pinch, rotate): as 'points', for two fingers."
    },
    "x2": {
      "type": "number",
      "description": "Swipe end."
    },
    "y2": {
      "type": "number"
    },
    "duration": {
      "type": "number",
      "description": "Seconds. A tap of 0.5 or more is a long press; a swipe takes 0.3 by default. A swipe under 33 ms may be re-timed."
    },
    "text": {
      "description": "Goes to the focused field and does not clear it first; a line break can press Return.",
      "type": "string"
    },
    "name": {
      "type": "string",
      "enum": [
        "HOME",
        "LOCK",
        "SIRI",
        "SIDE_BUTTON",
        "APPLE_PAY",
        "VOLUME_UP",
        "VOLUME_DOWN",
        "BACK",
        "PLAY_PAUSE"
      ],
      "description": "For 'button'. BACK and PLAY_PAUSE: Apple TV only."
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
      "description": "For 'press_key'; delete is backspace."
    },
    "count": {
      "type": "number",
      "minimum": 1,
      "maximum": 20,
      "description": "For 'press_key' and the volume buttons; default 1."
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
      "description": "For the set_ actions."
    },
    "direction": {
      "type": "string",
      "enum": [
        "left",
        "right"
      ],
      "description": "For 'rotate'; left is counter-clockwise."
    },
    "url": {
      "description": "For 'open_url': a URL or deep link.",
      "type": "string"
    },
    "angle": {
      "type": "number",
      "description": "For half_open: degrees, 1 to 179; default 130."
    },
    "element": {
      "description": "For 'tap' (optional): a few words for the user naming what you tap, at most 80 characters, e.g. 'Sign In button'. Name it only, with no reasons. These words never pick the point.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
