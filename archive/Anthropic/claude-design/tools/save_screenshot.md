---
tool: save_screenshot
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `save_screenshot`

## 1. Description（模型可见描述）

If you only want to SEE a page you just opened (or are about to open) with show_html, do not use this tool — pass `screenshot: true` to show_html instead (fall back here only if show_html reports its capture skipped or failed).

Take one or more screenshots of the preview pane, saved to disk (project filesystem) or in memory (PNG Blobs for getCaptures in run_script). Disk saves ALSO return the image(s) inline in this result — no follow-up view_image needed. To capture SEVERAL states, pass multiple steps[] in ONE call (each step optionally runs a JS snippet, waits, then captures) — never a series of single-step calls. For inspecting many states without writing files, use `multi_screenshot`.

Output modes (provide exactly one of save_path / in_memory_png_key):
- **Disk** (save_path): multiple captures get numerical prefixes ("screenshots/01-hero.png"); a single step saves without one.
- **In-memory** (in_memory_png_key): PNG Blobs for immediate use in `run_script` (e.g. building a PPTX). Implies hq=true. Read with `await getCaptures(key)` — the sandbox cannot read `window.__captures` directly. Lost on page refresh.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `hq` | `boolean` | No | `-` | PNG instead of low-quality JPEG. Much larger — AVOID unless you need lossless (e.g. PPTX export). Capped at 2576px. Default: false |
| `in_memory_png_key` | `string` | No | `-` | Key under which to stash captured PNG Blobs, retrievable via getCaptures(key) in run_script. Mutually exclusive with save_path. |
| `path` | `string` | No | `-` | The path of the HTML file you expect to be shown in the preview. Must match the file currently open. |
| `return_images` | `boolean` | No | `-` | Return the saved image(s) inline (≤4 steps: all; >4: first 2 + last 2 — use multi_screenshot for many states). Default: true. Set false for bulk export. |
| `save_path` | `string` | No | `-` | Destination file path relative to project root (e.g. "screenshots/hero.png"). Extension determines format — use .png or .jpg. Mutually exclusive with in_memory_png_key. |
| `steps` | `string` | No | `-` | Array of capture steps (max 100) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "save_screenshot",
  "parameters": {
    "properties": {
      "hq": {
        "description": "PNG instead of low-quality JPEG. Much larger — AVOID unless you need lossless (e.g. PPTX export). Capped at 2576px. Default: false",
        "type": "boolean"
      },
      "in_memory_png_key": {
        "description": "Key under which to stash captured PNG Blobs, retrievable via getCaptures(key) in run_script. Mutually exclusive with save_path.",
        "type": "string"
      },
      "path": {
        "description": "The path of the HTML file you expect to be shown in the preview. Must match the file currently open.",
        "type": "string"
      },
      "return_images": {
        "description": "Return the saved image(s) inline (≤4 steps: all; >4: first 2 + last 2 — use multi_screenshot for many states). Default: true. Set false for bulk export.",
        "type": "boolean"
      },
      "save_path": {
        "description": "Destination file path relative to project root (e.g. "screenshots/hero.png"). Extension determines format — use .png or .jpg. Mutually exclusive with in_memory_png_key.",
        "type": "string"
      },
      "steps": {
        "description": "Array of capture steps (max 100)",
        "items": {
          "properties": {
            "code": {
              "description": "JavaScript to execute in the preview before capturing. Never clear or remove localStorage/sessionStorage/indexedDB entries — storage is shared with the user's live view and may hold their work.",
              "type": "string"
            },
            "delay": {
              "description": "Milliseconds to wait before capturing. Default: 50 without code, 200 with code. Layout, fonts, and image readiness are detected automatically; set this only to wait for a CSS transition or animation to reach a specific frame.",
              "type": "number"
            }
          },
          "required": [],
          "type": "object"
        },
        "type": "array"
      }
    },
    "required": [
      "path",
      "steps"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
