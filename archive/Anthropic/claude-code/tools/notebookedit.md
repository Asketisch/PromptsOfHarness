---
tool: NotebookEdit
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - desktop-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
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

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `NotebookEditInput` / `NotebookEditOutput`.

### cloud-fable-5.1

Replaces, inserts, or deletes a single cell in a Jupyter notebook (.ipynb file).

Usage:
- You must use the Read tool on the notebook in this conversation before editing — this tool will fail otherwise.
- `notebook_path` must be an absolute path.
- `cell_id` is the `id` attribute shown in the Read tool's `<cell id="...">` output. It is required for `replace` and `delete`.
- `edit_mode` defaults to `replace`. Use `insert` to add a new cell after the cell with the given `cell_id` (or at the beginning of the notebook if `cell_id` is omitted) — `cell_type` is required when inserting. Use `delete` to remove the cell.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `notebook_path` | `string` | Yes | `-` | The absolute path to the Jupyter notebook file to edit (must be absolute, not relative) |
| `cell_id` | `string` | No | `-` | The ID of the cell to edit. When inserting a new cell, the new cell will be inserted after the cell with this ID, or at the beginning if not specified. |
| `new_source` | `string` | Yes | `-` | The new source for the cell |
| `cell_type` | `"code" | "markdown"` | No | `-` | The type of the cell (code or markdown). If not specified, it defaults to the current cell type. If using edit_mode=insert, this is required. |
| `edit_mode` | `"replace" | "insert" | "delete"` | No | `-` | The type of edit to make (replace, insert, delete). Defaults to replace. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface NotebookEditInput {
  /**
   * The absolute path to the Jupyter notebook file to edit (must be absolute, not relative)
   */
  notebook_path: string;
  /**
   * The ID of the cell to edit. When inserting a new cell, the new cell will be inserted after the cell with this ID, or at the beginning if not specified.
   */
  cell_id?: string;
  /**
   * The new source for the cell
   */
  new_source: string;
  /**
   * The type of the cell (code or markdown). If not specified, it defaults to the current cell type. If using edit_mode=insert, this is required.
   */
  cell_type?: "code" | "markdown";
  /**
   * The type of edit to make (replace, insert, delete). Defaults to replace.
   */
  edit_mode?: "replace" | "insert" | "delete";
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `NotebookEditOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `new_source` (`string`), `old_source` (`string`), `cell_id` (`string`), `cell_type` (`"code" | "markdown"`), `language` (`string`), `edit_mode` (`string`), `error` (`string`), `notebook_path` (`string`), `original_file` (`string`), `updated_file` (`string`)
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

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
   * The type that the cell had (replace/delete only). A type that nbformat does not define counts as raw.
   */
  old_cell_type?: "code" | "markdown" | "raw";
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
