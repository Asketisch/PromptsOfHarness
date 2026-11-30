---
tool: gen_pptx
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `gen_pptx`

## 1. Description（模型可见描述）

Export the deck currently showing in the user's preview to a .pptx file and trigger a download. The deck MUST be showing first — call show_to_user with its HTML path before this tool.

Runs a synthetic DOM capture per slide (you don't write the capture script): 'editable' emits native PowerPoint text/shapes/images; 'screenshots' emits a full-bleed PNG per slide. Speaker notes are read automatically from `<script type="application/json" id="speaker-notes">`.

Returns validation flags — read each and judge whether it's expected for THIS deck: duplicate_adjacent → showJs probably didn't navigate; slide_size_mismatch → wrong selector or resetTransformSelector; no_speaker_notes is fine for a deck without notes. Fix inputs and retry on real problems. The page reloads after capture; DOM mutations are reverted.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `filename` | `string` | No | `-` | Download filename without extension. Default 'deck'. |
| `fontSwaps` | `string` | No | `-` | Font substitutions applied via @font-face override before capture. |
| `googleFontImports` | `string` | No | `-` | Google Font families to inject before capture (weights 400-700). |
| `height` | `number` | No | `-` | Slide height in CSS px (e.g. 1080). |
| `hideSelectors` | `string` | No | `-` | Selectors to hide (display:none) before capture — nav arrows, progress bars, etc. |
| `mode` | `string (`editable`, `screenshots`)` | No | `-` | 'editable' (native shapes/text, default) or 'screenshots' (PNG per slide). |
| `offer_google_slides` | `boolean` | No | `-` | Set true ONLY when the user asked for Google Slides: the export dialog gains a 'Send to Google Slides' button, and the upload to their Drive happens only if they click it. Ignored with save_to_project_path. |
| `resetTransformSelector` | `string` | No | `-` | Selector to clear transform on AND force to width×height (use when the deck is scaled to fit). Also gets a `noscale` attribute — for <deck-stage> decks pass "deck-stage" so the component drops its shadow-DOM scale. |
| `save_to_project_path` | `string` | No | `-` | Optional project-relative path (e.g. 'export/deck.pptx') — write to the project instead of downloading. |
| `slides` | `number` | No | `-` | One entry per slide, in order. |
| `width` | `number` | No | `-` | Slide width in CSS px (e.g. 1920). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "gen_pptx",
  "parameters": {
    "properties": {
      "filename": {
        "description": "Download filename without extension. Default 'deck'.",
        "type": "string"
      },
      "fontSwaps": {
        "description": "Font substitutions applied via @font-face override before capture.",
        "items": {
          "properties": {
            "from": {
              "type": "string"
            },
            "to": {
              "type": "string"
            }
          },
          "required": [
            "from",
            "to"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "googleFontImports": {
        "description": "Google Font families to inject before capture (weights 400-700).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "height": {
        "description": "Slide height in CSS px (e.g. 1080).",
        "type": "number"
      },
      "hideSelectors": {
        "description": "Selectors to hide (display:none) before capture — nav arrows, progress bars, etc.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "mode": {
        "description": "'editable' (native shapes/text, default) or 'screenshots' (PNG per slide).",
        "enum": [
          "editable",
          "screenshots"
        ],
        "type": "string"
      },
      "offer_google_slides": {
        "description": "Set true ONLY when the user asked for Google Slides: the export dialog gains a 'Send to Google Slides' button, and the upload to their Drive happens only if they click it. Ignored with save_to_project_path.",
        "type": "boolean"
      },
      "resetTransformSelector": {
        "description": "Selector to clear transform on AND force to width×height (use when the deck is scaled to fit). Also gets a `noscale` attribute — for <deck-stage> decks pass "deck-stage" so the component drops its shadow-DOM scale.",
        "type": "string"
      },
      "save_to_project_path": {
        "description": "Optional project-relative path (e.g. 'export/deck.pptx') — write to the project instead of downloading.",
        "type": "string"
      },
      "slides": {
        "description": "One entry per slide, in order.",
        "items": {
          "properties": {
            "delay": {
              "description": "Ms to wait after showJs before capture. Default 600.",
              "type": "number"
            },
            "selector": {
              "description": "CSS selector for this slide's root element.",
              "type": "string"
            },
            "showJs": {
              "description": "JS to run in the iframe before capturing this slide (e.g. "goToSlide(0)"). Sync expression, no await (the delay covers transitions). Never clear or remove localStorage/sessionStorage/indexedDB — storage is shared with the user's live view.",
              "type": "string"
            }
          },
          "required": [
            "selector"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "width": {
        "description": "Slide width in CSS px (e.g. 1920).",
        "type": "number"
      }
    },
    "required": [
      "width",
      "height",
      "slides"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
