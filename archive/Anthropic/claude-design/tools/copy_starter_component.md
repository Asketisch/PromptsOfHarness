---
tool: copy_starter_component
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `copy_starter_component`

## 1. Description（模型可见描述）

Copy a starter component into the project — ready-made scaffolds for common design frames; use them instead of hand-drawing device bezels, deck shells, presentation grids, or tweak panels.

Kinds are plain JS web components (load with a normal `<script src>`) or JSX (load with `<script type="text/babel" src>`); in DC projects the Import hint in this tool's output gives each kind's right mount (a `<helmet>` script load + direct tags for web components; `<x-import>` for the deck shell and JSX). Pass the kind WITH its extension, exactly as listed.

Available kinds:
- [deck_stage.js](starter-components/deck-stage.js) — slide-deck shell web component. Use for ANY slide presentation. Handles scaling, keyboard nav, slide-count overlay, thumbnail rail (click to select/jump, shift/cmd-click to multi-select, Delete/Backspace or right-click to delete the selection in one step, drag to reorder, right-click to skip/move/duplicate), speaker-notes postMessage, and print-to-PDF (one page per slide). Programmatic nav: document.querySelector('deck-stage').goTo(n) (0-indexed).
- [ios_frame.jsx](starter-components/ios-frame.jsx) / [android_frame.jsx](starter-components/android-frame.jsx) — device bezels with status bars and keyboards. Use whenever the design needs to look like a real phone screen.
- [macos_window.jsx](starter-components/macos-window.jsx) / [browser_window.jsx](starter-components/browser-window.jsx) — desktop window chrome with traffic lights / tab bar.
- [tweaks_panel.jsx](starter-components/tweaks-panel.jsx) — Tweaks panel shell: `<TweaksPanel>` wires the host protocol; useTweaks(defaults) + setTweak handle state/persistence; ready-made TweakSection/Slider/Toggle/Radio/Select/Text/Number/Color/Button controls (Radio for 2–3 short options; Color takes 3-4 curated swatch options or whole 2–5-color palettes, never a free picker). Load with `<script type="text/babel" src="tweaks-panel.jsx"></script>` after React, before your app script. Build custom controls inside the panel when the Tweak* set doesn't cover a tweak.
- [image_slot.js](starter-components/image-slot.js) — `<image-slot>` web component: a drag-and-drop image placeholder the USER fills in. Shape via shape (rect/rounded/circle/pill), radius, or a CSS mask clip-path; fills its container by default (explicit width/height only for fixed-size slots). Give every slot a distinct id (the drop survives reload) and a placeholder saying what goes there. Plain HTML — `<script src="image-slot.js"></script>`.
- [doc_page.js](starter-components/doc-page.js) — `<doc-page>` web component: paged-document shell for printable documents (resume, memo, report, flier, poster, certificate, brochure). Decide pagination UP FRONT: a flowing document (write the content as one normal HTML flow inside; print paginates it — the default for reports, memos, long-form) or explicit pagination (one `<section class="page">` child per page — for a user-given or user-implied page count: one-page resume, two-sided flier, poster, certificate, richly laid-out brochure); if in doubt, ask the user. Flowing documents pin no paper size (the print engine paginates onto the user's real paper); explicitly paginated pages print at a FIXED page box with overflow hidden — letter by default, size="a4" for metric users, the user's export choice when made — design each .page to FILL the page box and fit letter and A4 alike without overlap (no viewport units). orientation="landscape" for landscape sheets. width/height (any absolute CSS length, e.g. width="22in" height="30in" for a poster) ONLY when the user gives an explicit size — the page then IS that size. content-width/content-height instead scale a fixed-size design onto the named sheet (size="letter"|"a4" names the sheet the fit is computed against — the one case where size matters; a4 for metric users). Do NOT write your own @page rule, desk background, page-break CSS, or fake page-card sheets — the component owns print geometry. slot="header"/"footer" elements repeat per printed page (flowing documents only).
- [animations_v3.jsx](starter-components/animations-v3.jsx) — continuous-composition animation engine: ONE element tree rendered from one authored-time clock, so elements persist and move across section boundaries by ordinary interpolation — the document declares its scene list as a JSON string literal in a plain inline `<script>` of the main file (so host-timeline edits write back into source), and the engine derives the cue table from it. ALWAYS use this for any animation piece — a design-components page whose primary content is the animation counts (helmet script + x-import is the starter case, not an exemption) — unless the animation is a minor accent inside a larger non-animation design or the user explicitly asks you not to. Hand-rolling a timeline silently removes the user's timeline editor (scene trims, speed changes, video export).
- [three_d_stage.js](starter-components/three-d-stage.js) — `<three-d-stage>` web component: full 3D viewer + exporter shell for three.js objects. The stage owns renderer, studio lighting, ground shadow, OrbitControls, an auto-framed camera, and a toolbar that downloads the shown object as OBJ+MTL or GLB. Requires the pinned three.js import map from the "3D object" skill in `<head>`. Build a THREE.Group of NAMED meshes/materials in a module script, await stage.ready, then stage.setObject(group). Attributes: name (export basename), background, autorotate.

The tool writes the file and returns its path plus the component's usage notes (load order, exports, a minimal example). Use read_file on the copied file if you need the full source.

If the project already has a copy, calling this tool again overwrites it with the current version — that is the supported way to upgrade a stale starter (e.g. when a user asks for the latest deck/rail features). The page's own content (slides, scenes, tweak values) lives in the page's files and is untouched. Two cautions: copy to the SAME path the page's existing import references (a starter that lives in templates/`<slug>`/ or a subdirectory must be upgraded there, not at the project root); and if the existing copy was locally modified after it was copied, overwriting discards those edits — diff or skim the copy first when you aren't sure it's pristine.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `directory` | `string` | No | `-` | Optional subdirectory to copy into (e.g. "frames/"). Defaults to project root. |
| `kind` | `string (`ios_frame.jsx`, `android_frame.jsx`, `macos_window.jsx`, `browser_window.jsx`, `animations_v3.jsx`, `tweaks_panel.jsx`, `deck_stage.js`, `doc_page.js`, ...)` | Yes | `-` | Which starter component to copy. Must include the file extension (.js or .jsx) exactly as listed. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "copy_starter_component",
  "parameters": {
    "properties": {
      "directory": {
        "description": "Optional subdirectory to copy into (e.g. "frames/"). Defaults to project root.",
        "type": "string"
      },
      "kind": {
        "description": "Which starter component to copy. Must include the file extension (.js or .jsx) exactly as listed.",
        "enum": [
          "ios_frame.jsx",
          "android_frame.jsx",
          "macos_window.jsx",
          "browser_window.jsx",
          "animations_v3.jsx",
          "tweaks_panel.jsx",
          "deck_stage.js",
          "doc_page.js",
          "image_slot.js",
          "three_d_stage.js"
        ],
        "type": "string"
      }
    },
    "required": [
      "kind"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
