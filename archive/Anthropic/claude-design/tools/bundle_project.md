---
tool: bundle_project
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `bundle_project`

## 1. Description（模型可见描述）

Bundle an HTML design into a single self-contained file and return a short-lived public URL for it, suitable for handing to a partner service's import-from-url tool. Runs the same inliner as super_inline_html, writes the result to the project, and mints a URL that expires in ~10 minutes and stops working after a few fetches.

Returns {url, bundled_path, size_bytes, expires_at}. The URL is single-use in practice — call the partner's import tool immediately and do not reuse the URL across retries; call this tool again for a fresh one.

The input HTML MUST contain a `<template id="__bundler_thumbnail">` splash (same requirement as super_inline_html).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `input_path` | `string` | Yes | `-` | Project-relative path to the source HTML file to bundle and publish |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "bundle_project",
  "parameters": {
    "properties": {
      "input_path": {
        "description": "Project-relative path to the source HTML file to bundle and publish",
        "type": "string"
      }
    },
    "required": [
      "input_path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
