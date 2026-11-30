---
tool: NotebookEdit
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.1.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.1.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
  - desktop-fable-5.1
  - desktop-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - headless-fable-5.1
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `NotebookEdit`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Replaces, inserts, or deletes a single cell in a Jupyter notebook (.ipynb file).

Usage:
- You must use the Read tool on the notebook in this conversation before editing — this tool will fail otherwise.
- `notebook_path` must be an absolute path.
- `cell_id` is the `id` attribute shown in the Read tool's `<cell id="...">` output. It is required for `replace` and `delete`.
- `edit_mode` defaults to `replace`. Use `insert` to add a new cell after the cell with the given `cell_id` (or at the beginning of the notebook if `cell_id` is omitted) — `cell_type` is required when inserting. Use `delete` to remove the cell.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `NotebookEditInput` / `NotebookEditOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cell_id` | `string` | No | `-` | The ID of the cell to edit. When inserting a new cell, the new cell will be inserted after the cell with this ID, or at the beginning if not specified. |
| `cell_type` | `string (`code`, `markdown`)` | No | `-` | The type of the cell (code or markdown). If not specified, it defaults to the current cell type. If using edit_mode=insert, this is required. |
| `edit_mode` | `string (`replace`, `insert`, `delete`)` | No | `-` | The type of edit to make (replace, insert, delete). Defaults to replace. |
| `new_source` | `string` | Yes | `-` | The new source for the cell |
| `notebook_path` | `string` | Yes | `-` | The absolute path to the Jupyter notebook file to edit (must be absolute, not relative) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "cell_id": {
      "description": "The ID of the cell to edit. When inserting a new cell, the new cell will be inserted after the cell with this ID, or at the beginning if not specified.",
      "type": "string"
    },
    "cell_type": {
      "description": "The type of the cell (code or markdown). If not specified, it defaults to the current cell type. If using edit_mode=insert, this is required.",
      "enum": [
        "code",
        "markdown"
      ],
      "type": "string"
    },
    "edit_mode": {
      "description": "The type of edit to make (replace, insert, delete). Defaults to replace.",
      "enum": [
        "replace",
        "insert",
        "delete"
      ],
      "type": "string"
    },
    "new_source": {
      "description": "The new source for the cell",
      "type": "string"
    },
    "notebook_path": {
      "description": "The absolute path to the Jupyter notebook file to edit (must be absolute, not relative)",
      "type": "string"
    }
  },
  "required": [
    "notebook_path",
    "new_source"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `NotebookEditOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `new_source` (`string`), `old_source` (`string`), `cell_id` (`string`), `cell_type` (`"code" | "markdown"`), `language` (`string`), `edit_mode` (`string`), `error` (`string`), `notebook_path` (`string`), `original_file` (`string`), `updated_file` (`string`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface NotebookEditOutput {
  /**
   * The new source code that was written to the cell
   */
  new_source: string;
  /**
   * The previous cell source (replace/delete only). Enables cell-relative diff rendering without re-reading the notebook.
   */
  old_source?: string;
  /**
   * The ID of the cell that was edited
   */
  cell_id?: string;
  /**
   * The type of the cell
   */
  cell_type: "code" | "markdown";
  /**
   * The programming language of the notebook
   */
  language: string;
  /**
   * The edit mode that was used
   */
  edit_mode: string;
  /**
   * Error message if the operation failed
   */
  error?: string;
  /**
   * The path to the notebook file
   */
  notebook_path: string;
  /**
   * The original notebook content before modification
   */
  original_file: string;
  /**
   * The updated notebook content after modification
   */
  updated_file: string;
}
```

</details>
