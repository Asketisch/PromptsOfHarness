---
tool: str_replace_editor
harness: deepseek-harness
source_path: packages/fs/tool-str-replace-editor/src/index.ts
schema_origin: dsl
output_contract: structured-and-rendered
---

# `str_replace_editor`

## 1. Description（模型可见描述）

The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`. |
| `path` | `string` | Yes | `-` | Absolute path to file or directory, e.g. `/repo/file.py` or `/repo`. |
| `file_text` | `string` | No | `-` | Required string parameter of `create` command, with the content of the file to be created. A null placeholder is treated as omitted by commands that do not use this parameter. |
| `insert_line` | `integer` | No | `-` | Required integer parameter of `insert` command. The `new_str` will be inserted AFTER the line `insert_line` of `path`. A null placeholder is treated as omitted by commands that do not use this parameter. |
| `new_str` | `string` | No | `-` | Optional string parameter of `str_replace` command containing the new string (if omitted, no string will be added). Required string parameter of `insert` command containing the string to insert. A null placeholder is accepted only by commands that do not use this parameter. |
| `old_str` | `string` | No | `-` | Required string parameter of `str_replace` command containing the string in `path` to replace. A null placeholder is treated as omitted by commands that do not use this parameter. |
| `view_range` | `array` | No | `-` | Optional parameter of `view` command when `path` points to a file. If omitted or null, the full file is shown. If provided, the file will be shown in the indicated line number range, e.g. [11, 12] will show lines 11 and 12. Indexing at 1 to start. Setting `[start_line, -1]` shows all lines from `start_line` to the end of the file. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      command: {
        type: 'string',
        required: true,
        enum: ['view', 'create', 'str_replace', 'insert'],
        description: 'The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`.',
      },
      path: {
        type: 'string',
        required: true,
        description: 'Absolute path to file or directory, e.g. `/repo/file.py` or `/repo`.',
      },
      file_text: {
        oneOf: [{ type: 'string' }, { type: 'null' }],
        description: 'Required string parameter of `create` command, with the content of the file to be created. A null placeholder is treated as omitted by commands that do not use this parameter.',
      },
      insert_line: {
        oneOf: [{ type: 'integer' }, { type: 'null' }],
        description: 'Required integer parameter of `insert` command. The `new_str` will be inserted AFTER the line `insert_line` of `path`. A null placeholder is treated as omitted by commands that do not use this parameter.',
      },
      new_str: {
        oneOf: [{ type: 'string' }, { type: 'null' }],
        description: 'Optional string parameter of `str_replace` command containing the new string (if omitted, no string will be added). Required string parameter of `insert` command containing the string to insert. A null placeholder is accepted only by commands that do not use this parameter.',
      },
      old_str: {
        oneOf: [{ type: 'string' }, { type: 'null' }],
        description: 'Required string parameter of `str_replace` command containing the string in `path` to replace. A null placeholder is treated as omitted by commands that do not use this parameter.',
      },
      view_range: {
        oneOf: [
          { type: 'array', items: { type: 'integer' } },
          { type: 'null' },
        ],
        description: 'Optional parameter of `view` command when `path` points to a file. If omitted or null, the full file is shown. If provided, the file will be shown in the indicated line number range, e.g. [11, 12] will show lines 11 and 12. Indexing at 1 to start. Setting `[start_line, -1]` shows all lines from `start_line` to the end of the file.',
      },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: { type: 'string' },
      render: (_args, value) => [{ type: 'text', text: value }],
    }
```

</details>
