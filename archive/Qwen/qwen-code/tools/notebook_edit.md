---
tool: notebook_edit
harness: qwen-code
source_path: packages/core/src/tools/notebook-edit.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `notebook_edit`

## 1. Description（模型可见描述）

Edits a Jupyter notebook (.ipynb). Use this instead of ${ToolNames.EDIT} or ${ToolNames.WRITE_FILE} for cells. Always read the notebook first with ${ToolNames.READ_FILE}, then use the cell IDs from that output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `notebook_path` | `string` | Yes | `-` | Absolute path to the Jupyter notebook file to edit. Must end with .ipynb. |
| `cell_id` | `string` | No | `-` | Target cell ID from read_file output, or cell-N 0-based fallback. Required for replace and delete. For insert, the new cell is inserted after this cell; if omitted, inserted at the beginning. |
| `new_source` | `string` | No | `-` | New source content for replace and insert operations. Not required for delete. |
| `cell_type` | `string` | No | `-` | Cell type for inserted cells or type conversion on replace. |
| `edit_mode` | `string` | No | `-` | Notebook edit operation. Defaults to replace. |
| `record_as_artifact` | `boolean` | No | `-` | Refresh existing only. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        properties: {
          notebook_path: {
            description:
              'Absolute path to the Jupyter notebook file to edit. Must end with .ipynb.',
            type: 'string',
          },
          cell_id: {
            description:
              'Target cell ID from read_file output, or cell-N 0-based fallback. Required for replace and delete. For insert, the new cell is inserted after this cell; if omitted, inserted at the beginning.',
            type: 'string',
          },
          new_source: {
            description:
              'New source content for replace and insert operations. Not required for delete.',
            type: 'string',
          },
          cell_type: {
            description:
              'Cell type for inserted cells or type conversion on replace.',
            type: 'string',
            enum: ['code', 'markdown'],
          },
          edit_mode: {
            description: 'Notebook edit operation. Defaults to replace.',
            type: 'string',
            enum: ['replace', 'insert', 'delete'],
          },
          record_as_artifact: {
            description: 'Refresh existing only.',
            type: 'boolean',
          },
        },
        required: ['notebook_path'],
        additionalProperties: false,
        type: 'object',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Edit`
