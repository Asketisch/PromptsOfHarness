---
tool: fig_materialize
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_materialize`

## 1. Description（模型可见描述）

Extract named components, frames, design tokens or text styles from the mounted .fig as real, runnable design-system files written into the project. Materialize selectively — just what the task needs; but for a full design-system import (the whole file is in scope), materialize the complete component set rather than a sample.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `components` | `string` | No | `-` | Component names (e.g. "Button") or Figma node ids ("12:34") to extract as <Name>.jsx + <Name>.d.ts. Components they instance are extracted too. |
| `dest` | `string` | No | `-` | Project directory that receives ALL output — .jsx/.d.ts, assets/, and generated fig-*.css (default "components"). Use the directory where this design system already keeps its components; "" means the project root. |
| `frames` | `string` | No | `-` | Frame node ids ("12:34") or VFS directory paths ("/home/hero") to extract as runnable screen components, along with the components they use. |
| `moduleFormat` | `string (`esm`, `bundle`, `icon-data`)` | No | `-` | 'esm' (default) = per-component <Name>.jsx + <Name>.d.ts with real imports — use when building or extending a design system. 'bundle' = one self-contained, pre-transpiled Components.bundle.js (plain JS, no Babel needed; components exposed on window) plus Components.d.ts, the bundle's API catalog — you MUST read the .d.ts before using the bundle (component names derive from Figma layer names and may differ). Use bundle mode inside a single design/prototype that loads it via a script tag or x-import. 'icon-data' = one icon-data.js mapping component name → { viewBox, body } SVG path markup, plus an Icon.jsx wrapper and Icon.d.ts (the name index). Use for icon sets — pass every icon component name in one call instead of materializing per-icon .jsx files; render with <Icon name="Add" size={20} />, or read icon-data.js directly for the raw path data. |
| `overwrite` | `boolean` | No | `-` | Replace files that already exist at the destination (default false: existing files are skipped and reported). |
| `tokens` | `boolean` | No | `-` | Also write fig-tokens.css (Figma Variables as CSS custom properties). Included automatically when materialized components reference Variables. |
| `typography` | `boolean` | No | `-` | Also write fig-typography.css (text/effect styles as CSS classes). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_materialize",
  "parameters": {
    "properties": {
      "components": {
        "description": "Component names (e.g. "Button") or Figma node ids ("12:34") to extract as <Name>.jsx + <Name>.d.ts. Components they instance are extracted too.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dest": {
        "description": "Project directory that receives ALL output — .jsx/.d.ts, assets/, and generated fig-*.css (default "components"). Use the directory where this design system already keeps its components; "" means the project root.",
        "type": "string"
      },
      "frames": {
        "description": "Frame node ids ("12:34") or VFS directory paths ("/home/hero") to extract as runnable screen components, along with the components they use.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "moduleFormat": {
        "description": "'esm' (default) = per-component <Name>.jsx + <Name>.d.ts with real imports — use when building or extending a design system. 'bundle' = one self-contained, pre-transpiled Components.bundle.js (plain JS, no Babel needed; components exposed on window) plus Components.d.ts, the bundle's API catalog — you MUST read the .d.ts before using the bundle (component names derive from Figma layer names and may differ). Use bundle mode inside a single design/prototype that loads it via a script tag or x-import. 'icon-data' = one icon-data.js mapping component name → { viewBox, body } SVG path markup, plus an Icon.jsx wrapper and Icon.d.ts (the name index). Use for icon sets — pass every icon component name in one call instead of materializing per-icon .jsx files; render with <Icon name="Add" size={20} />, or read icon-data.js directly for the raw path data.",
        "enum": [
          "esm",
          "bundle",
          "icon-data"
        ],
        "type": "string"
      },
      "overwrite": {
        "description": "Replace files that already exist at the destination (default false: existing files are skipped and reported).",
        "type": "boolean"
      },
      "tokens": {
        "description": "Also write fig-tokens.css (Figma Variables as CSS custom properties). Included automatically when materialized components reference Variables.",
        "type": "boolean"
      },
      "typography": {
        "description": "Also write fig-typography.css (text/effect styles as CSS classes).",
        "type": "boolean"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
