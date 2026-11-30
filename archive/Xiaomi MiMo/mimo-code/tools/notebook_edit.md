---
tool: notebook_edit
harness: mimo-code
source_path: packages/cli/src/tool/notebook-edit.ts
evidence_paths:
  - packages/cli/src/tool/notebook-edit.ts
  - packages/cli/src/tool/notebook-edit.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `notebook_edit`

## 1. Description（模型可见描述）

Replaces, inserts, or deletes a single cell in a Jupyter notebook (.ipynb file).

Usage:
- Prefer using your Read tool on the notebook first so cell ids and sources match current disk contents. The tool still loads and validates the notebook at apply time.
- `notebook_path` identifies the `.ipynb` file to edit.
- `cell_id` is the `id` attribute shown in the Read tool's `<cell id="...">` output. It is required for `replace` and `delete`. For older notebooks (nbformat_minor < 5) where cells have no real `id`, you can pass a positional reference like `#0`, `#1`, etc. (0-based index). On first edit, missing ids are auto-generated and the notebook is upgraded to nbformat_minor 5.
- `edit_mode` defaults to `replace`. Use `insert` to add a new cell after the cell with the given `cell_id` (or at the beginning of the notebook if `cell_id` is omitted) — `cell_type` is required when inserting. Use `delete` to remove the cell.
- For `replace`, the cell type is preserved unless `cell_type` is explicitly provided.
- `new_source` is the cell's full new content (required for `replace` and `insert`, ignored for `delete`).
- This tool understands the Jupyter notebook cell structure and modifies cells in place — prefer it over Write / Edit for `.ipynb` files so the surrounding JSON, outputs, and metadata stay intact.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `notebook_path` | `string` | Yes | `-` | Path to the .ipynb file |
| `cell_id` | `string` | No | `-` |  |
| `new_source` | `string` | No | `-` | The cell's new content. Required for replace and insert; ignored for delete. |
| `cell_type` | `string` | No | `-` | Cell type. Required for insert; for replace, defaults to the existing cell's type. |
| `edit_mode` | `string` | No | `-` | Operation to perform. Defaults to replace. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  notebook_path: z.string().describe("Path to the .ipynb file"),
  cell_id: z
    .string()
    .optional()
    .describe(
      "Cell id from the `read` tool's <cell id=\"...\"> output. Required for replace/delete; for insert, the new cell is added after this cell (or at the beginning if omitted).",
    ),
  new_source: z.string().optional().describe("The cell's new content. Required for replace and insert; ignored for delete."),
  cell_type: z
    .enum(["code", "markdown"])
    .optional()
    .describe("Cell type. Required for insert; for replace, defaults to the existing cell's type."),
  edit_mode: z
    .enum(["replace", "insert", "delete"])
    .optional()
    .describe("Operation to perform. Defaults to replace."),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
