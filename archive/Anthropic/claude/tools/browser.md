---
tool: browser
harness: claude
source_path: Anthropic/tools/browser-use-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - browser-use-tool
---

# `browser`

## 1. Description（模型可见描述）

Operate a web browser: navigate, read page content, click elements, fill forms, and take screenshots — all in the browser's viewport.
* Coordinates are viewport pixels: the pixel space of a full-viewport `screenshot`, origin top-left. There is no surrounding desktop; the browser viewport is the entire visual environment.
* Clicks and other pointer actions take a `target`, which is either a viewport coordinate (`{"type": "coordinate", "x": ..., "y": ...}`) or an element reference (`{"type": "ref", "ref": "ref_N"}`).
* Element references come from `read_page` and `find`, which return an accessibility tree tagged like `button "Submit" [ref_7]`. Prefer reference-based targets over coordinates when a reference is available — they're robust to layout shifts. References are scoped to the tab that produced them and go stale after navigation; re-read the page if one fails.
* `get_page_text` returns the page's visible text as plain text — suited to reading articles and documentation without a screenshot round trip.
* `form_input` sets an input, textarea, select, or checkbox directly by reference. Use it instead of click+type when you have a reference.
* Every page-targeting action takes an optional `tab_id` (default: the active tab). `list_tabs` enumerates tabs; `new_tab` opens one; `switch_tab` changes the active tab; `close_tab` closes one.
* `zoom` returns a cropped screenshot of a viewport region for close inspection; its `region` is in the same viewport-pixel space as everything else.
* Pages can take time to load or re-render — use `wait` between actions when needed, and re-read after navigation.
* CRITICAL - ALWAYS BATCH ACTIONS: You MUST combine as many actions as possible into a SINGLE tool call. Each tool call has significant latency overhead, so batching is essential for efficiency. Do NOT make separate calls for actions you can predict the outcome of.
* You do NOT need a screenshot or `read_page` after every action. Only observe when you genuinely need the result to decide what to do next.
* A typical reference-based flow is `read_page` (or `find`) in one call → then, using the refs it returned, `form_input` + `left_click` + `key` batched in the next call. Refs come from a prior turn's result; never guess them.
* Example of GOOD batching (1 call instead of 4, refs from a previous read_page): actions=[{"action": "form_input", "target": {"type": "ref", "ref": "ref_7"}, "value": "alice"}, {"action": "form_input", "target": {"type": "ref", "ref": "ref_9"}, "value": "secret"}, {"action": "left_click", "target": {"type": "ref", "ref": "ref_11"}}, {"action": "screenshot"}].
* For navigation + first observation, batch them together: actions=[{"action": "navigate", "url": "https://example.com"}, {"action": "read_page", "filter": "interactive"}].

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `any` | Yes | `-` |  |
| `x` | `integer` | Yes | `-` | Pixels from the left edge of the viewport. |
| `y` | `integer` | Yes | `-` | Pixels from the top edge of the viewport. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "browser",
  "parameters": {
    "$defs": {
      "CoordinateTarget": {
        "additionalProperties": false,
        "description": "A point in the browser viewport, in viewport pixels (the same frame as a full-viewport screenshot).",
        "properties": {
          "type": {
            "const": "coordinate"
          },
          "x": {
            "description": "Pixels from the left edge of the viewport.",
            "minimum": 0,
            "type": "integer"
          },
          "y": {
            "description": "Pixels from the top edge of the viewport.",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "type",
          "x",
          "y"
        ],
        "type": "object"
      },
      "Modifiers": {
        "description": "Optional modifier key chord to hold for the duration of this action (e.g. "shift", "ctrl+shift", "cmd+alt").",
        "type": "string"
      },
      "RefTarget": {
        "additionalProperties": false,
        "description": "An element on the page, identified by a reference from a prior `read_page` or `find` result. References are scoped to the tab that produced them and become stale after navigation or a major re-render.",
        "properties": {
          "ref": {
            "description": "An element reference (e.g. "ref_7") returned by a prior `read_page` or `find` result.",
            "type": "string"
          },
          "type": {
            "const": "ref"
          }
        },
        "required": [
          "type",
          "ref"
        ],
        "type": "object"
      },
      "TabId": {
        "description": "Tab to act on. Defaults to the active tab when omitted.",
        "type": "string"
      },
      "Target": {
        "description": "Where to act: either a viewport coordinate or an element reference.",
        "oneOf": [
          {
            "$ref": "#/$defs/CoordinateTarget"
          },
          {
            "$ref": "#/$defs/RefTarget"
          }
        ]
      }
    },
    "properties": {
      "actions": {
        "description": "List of browser actions to execute in sequence. ALWAYS batch multiple actions into a single call to minimize round trips — each call has significant latency overhead. You do NOT need a screenshot or read_page after every action; only observe when you need the result to decide what to do next. Example: [{"action": "navigate", "url": "https://example.com"}, {"action": "find", "query": "search bar"}].",
        "items": {
          "anyOf": [
            {
              "additionalProperties": false,
              "description": "Navigate to a URL, or go back/forward/reload in history. The protocol may be omitted (defaults to https://).",
              "properties": {
                "action": {
                  "const": "navigate"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "url": {
                  "description": "The URL to navigate to, or "back" / "forward" / "reload" for history navigation.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "url"
              ],
              "title": "Navigate",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "List all open tabs with each tab's tab_id, title, and URL.",
              "properties": {
                "action": {
                  "const": "list_tabs"
                }
              },
              "required": [
                "action"
              ],
              "title": "ListTabs",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Open a new empty tab and return its tab_id.",
              "properties": {
                "action": {
                  "const": "new_tab"
                }
              },
              "required": [
                "action"
              ],
              "title": "NewTab",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Make the tab with the given tab_id the active tab — the tab that actions without a tab_id apply to.",
              "properties": {
                "action": {
                  "const": "switch_tab"
                },
                "tab_id": {
                  "description": "The tab to switch to.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "tab_id"
              ],
              "title": "SwitchTab",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Close the tab with the given tab_id.",
              "properties": {
                "action": {
                  "const": "close_tab"
                },
                "tab_id": {
                  "description": "The tab to close.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "tab_id"
              ],
              "title": "CloseTab",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Return a structured accessibility tree of the page (or the subtree rooted at `ref`), with element references like [ref_7] that can be used as targets on later actions. Output is capped at 50,000 characters — narrow with `ref` or a smaller `depth` when exceeded.",
              "properties": {
                "action": {
                  "const": "read_page"
                },
                "depth": {
                  "description": "Maximum tree depth. Default 15.",
                  "minimum": 1,
                  "type": "integer"
                },
                "filter": {
                  "description": "Which elements to include. Omitted: every visible element. "interactive": interactive elements only. "all": additionally includes off-viewport elements.",
                  "enum": [
                    "all",
                    "interactive"
                  ],
                  "type": "string"
                },
                "ref": {
                  "description": "Element reference to read a subtree from. Omit to read from the page root.",
                  "type": "string"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action"
              ],
              "title": "ReadPage",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Return the page's visible text content as plain text, prioritizing article content. Suited to articles, documentation, and other text-heavy pages.",
              "properties": {
                "action": {
                  "const": "get_page_text"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action"
              ],
              "title": "GetPageText",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Find elements matching a natural-language description (e.g. "search bar", "add to cart button") and return up to 20 matches with element references.",
              "properties": {
                "action": {
                  "const": "find"
                },
                "query": {
                  "description": "Natural-language description of the element(s) to find.",
                  "type": "string"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action",
                "query"
              ],
              "title": "Find",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Set the value of a form element (input, textarea, select, checkbox). Use a boolean for checkboxes, an option value or text for selects.",
              "properties": {
                "action": {
                  "const": "form_input"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/RefTarget"
                },
                "value": {
                  "description": "The value to set.",
                  "type": [
                    "string",
                    "number",
                    "boolean"
                  ]
                }
              },
              "required": [
                "action",
                "target",
                "value"
              ],
              "title": "FormInput",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Scroll an element into view.",
              "properties": {
                "action": {
                  "const": "scroll_to"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/RefTarget"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "ScrollTo",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Capture the current browser viewport.",
              "properties": {
                "action": {
                  "const": "screenshot"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action"
              ],
              "title": "Screenshot",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Return a cropped screenshot of the given viewport region, scaled up for closer inspection — useful for small icons, buttons, or text. Coordinates are in the same viewport-pixel space as a full screenshot.",
              "properties": {
                "action": {
                  "const": "zoom"
                },
                "region": {
                  "description": "[x0, y0, x1, y1] in viewport pixels.",
                  "items": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "maxItems": 4,
                  "minItems": 4,
                  "type": "array"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action",
                "region"
              ],
              "title": "Zoom",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Left-click at a viewport coordinate or on an element by reference.",
              "properties": {
                "action": {
                  "const": "left_click"
                },
                "modifiers": {
                  "$ref": "#/$defs/Modifiers"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "LeftClick",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Right-click at a viewport coordinate or on an element by reference.",
              "properties": {
                "action": {
                  "const": "right_click"
                },
                "modifiers": {
                  "$ref": "#/$defs/Modifiers"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "RightClick",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Middle-click at a viewport coordinate or on an element by reference.",
              "properties": {
                "action": {
                  "const": "middle_click"
                },
                "modifiers": {
                  "$ref": "#/$defs/Modifiers"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "MiddleClick",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Double left-click at a viewport coordinate or on an element by reference.",
              "properties": {
                "action": {
                  "const": "double_click"
                },
                "modifiers": {
                  "$ref": "#/$defs/Modifiers"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "DoubleClick",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Triple left-click at a viewport coordinate or on an element by reference (typically selects a line or paragraph).",
              "properties": {
                "action": {
                  "const": "triple_click"
                },
                "modifiers": {
                  "$ref": "#/$defs/Modifiers"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "TripleClick",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Move the cursor to a coordinate or element without clicking.",
              "properties": {
                "action": {
                  "const": "hover"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/Target"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "Hover",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Press at `from`, drag to `target`, release. Both must be coordinate targets.",
              "properties": {
                "action": {
                  "const": "left_click_drag"
                },
                "from": {
                  "$ref": "#/$defs/CoordinateTarget"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/CoordinateTarget"
                }
              },
              "required": [
                "action",
                "from",
                "target"
              ],
              "title": "LeftClickDrag",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Press and hold the left mouse button at a viewport coordinate. Pair with left_mouse_up to perform a custom drag.",
              "properties": {
                "action": {
                  "const": "left_mouse_down"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/CoordinateTarget"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "LeftMouseDown",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Release the left mouse button at a viewport coordinate.",
              "properties": {
                "action": {
                  "const": "left_mouse_up"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/CoordinateTarget"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "LeftMouseUp",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Move the pointer to a viewport coordinate without clicking.",
              "properties": {
                "action": {
                  "const": "mouse_move"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/CoordinateTarget"
                }
              },
              "required": [
                "action",
                "target"
              ],
              "title": "MouseMove",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Scroll at a viewport position. `target` must be a coordinate target.",
              "properties": {
                "action": {
                  "const": "scroll"
                },
                "scroll_amount": {
                  "description": "Scroll-wheel notches (1–10). Default 3.",
                  "maximum": 10,
                  "minimum": 1,
                  "type": "integer"
                },
                "scroll_direction": {
                  "enum": [
                    "up",
                    "down",
                    "left",
                    "right"
                  ],
                  "type": "string"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "target": {
                  "$ref": "#/$defs/CoordinateTarget"
                }
              },
              "required": [
                "action",
                "target",
                "scroll_direction"
              ],
              "title": "Scroll",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Type a literal string at the current focus.",
              "properties": {
                "action": {
                  "const": "type"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "text": {
                  "description": "The text to type.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "text"
              ],
              "title": "Type",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Press a key or key chord. Use "+" to combine modifiers with a key (e.g. "ctrl+a", "cmd+shift+p") and space to sequence presses (e.g. "Backspace Backspace Delete"). Common names like "Return", "Tab", "Escape", "BackSpace" are supported.",
              "properties": {
                "action": {
                  "const": "key"
                },
                "repeat": {
                  "description": "Number of times to repeat. Default 1.",
                  "maximum": 100,
                  "minimum": 1,
                  "type": "integer"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "text": {
                  "description": "The key, chord, or space-separated sequence to press.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "text"
              ],
              "title": "Key",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Hold a key or key chord down for a duration, then release it. Uses the same key names and "+" chord syntax as the key action.",
              "properties": {
                "action": {
                  "const": "hold_key"
                },
                "duration": {
                  "description": "Seconds to hold the key down (maximum 30).",
                  "maximum": 30,
                  "minimum": 0,
                  "type": "number"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                },
                "text": {
                  "description": "The key or chord to hold.",
                  "type": "string"
                }
              },
              "required": [
                "action",
                "text",
                "duration"
              ],
              "title": "HoldKey",
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Pause for the given duration.",
              "properties": {
                "action": {
                  "const": "wait"
                },
                "duration": {
                  "description": "Seconds to wait (maximum 30).",
                  "maximum": 30,
                  "minimum": 0,
                  "type": "number"
                },
                "tab_id": {
                  "$ref": "#/$defs/TabId"
                }
              },
              "required": [
                "action",
                "duration"
              ],
              "title": "Wait",
              "type": "object"
            }
          ]
        },
        "type": "array"
      }
    },
    "required": [
      "actions"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
