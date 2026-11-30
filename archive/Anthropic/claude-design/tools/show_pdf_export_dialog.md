---
tool: show_pdf_export_dialog
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `show_pdf_export_dialog`

## 1. Description（模型可见描述）

```text
Show the PDF export dialog for an HTML file. PDF export is print-based: the dialog leads to the browser print view, where the user saves the page as a PDF. When the export was started from the user's own Export click the print view opens directly; otherwise the dialog asks the user to continue to the export themselves — the tool result says which happened. Fails unless the document is print-based: built on <deck-stage> or <doc-page>, or declaring <meta name="omelette-owns-print"> (a -print copy of such a page also qualifies) — allow_non_print_document overrides that check when the user needs an as-is export. Also fails when a -print copy's provenance stamp (<meta name="omelette-print-source">) is missing or no longer matches its source's current version — regenerate the copy from a fresh read of the source; that refusal is never overridable.
```

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `allow_non_print_document` | `boolean` | No | `-` | Escape hatch: set true ONLY when the user needs this exact page exported as-is even though it is not print-based (no <deck-stage> or <doc-page> tag and no omelette-owns-print meta). The browser then paginates the screen layout with default page breaks, which usually looks poor — prefer making the document print-based first. Has no effect on documents that are already print-based. |
| `project_relative_file_path` | `string` | Yes | `-` | Path relative to project root |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "show_pdf_export_dialog",
  "parameters": {
    "properties": {
      "allow_non_print_document": {
        "description": "Escape hatch: set true ONLY when the user needs this exact page exported as-is even though it is not print-based (no <deck-stage> or <doc-page> tag and no omelette-owns-print meta). The browser then paginates the screen layout with default page breaks, which usually looks poor — prefer making the document print-based first. Has no effect on documents that are already print-based.",
        "type": "boolean"
      },
      "project_relative_file_path": {
        "description": "Path relative to project root",
        "type": "string"
      }
    },
    "required": [
      "project_relative_file_path"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
