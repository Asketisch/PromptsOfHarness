Edits a Jupyter notebook (.ipynb). Use this instead of ${ToolNames.EDIT} or ${ToolNames.WRITE_FILE} for cells. Always read the notebook first with ${ToolNames.READ_FILE}, then use the cell IDs from that output.

---

## 描述 1

Absolute path to the Jupyter notebook file to edit. Must end with .ipynb.

## 描述 2

Target cell ID from read_file output, or cell-N 0-based fallback. Required for replace and delete. For insert, the new cell is inserted after this cell; if omitted, inserted at the beginning.

## 描述 3

New source content for replace and insert operations. Not required for delete.

## 描述 4

Cell type for inserted cells or type conversion on replace.

## 描述 5

Notebook edit operation. Defaults to replace.

## 描述 6

Refresh existing only.
