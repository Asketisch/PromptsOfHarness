---
tool: read_file
harness: mistral-vibe
source_path: vibe/core/tools/builtins/read_file.py
evidence_paths:
  - vibe/core/tools/builtins/read_file.py
  - vibe/core/tools/builtins/prompts/read_file.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `read_file`

## 1. Description（模型可见描述）

Read a file. Use absolute paths. For large files, use `offset` and `limit` to page through sections. Use `grep` to find specific content instead of reading sequentially. Do not read binary or model weight files (.bin, .safetensors, .pt, .gguf).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to read |
| `offset` | `number` | No | `null` | The line number to start reading from (1-indexed) |
| `limit` | `number` | No | `2000` | The maximum number of lines to read |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class ReadFileArgs(BaseModel):
    file_path: ToolPath = Field(description="The absolute path to the file to read")
    offset: int | None = Field(
        default=None,
        ge=1,
        description="The line number to start reading from (1-indexed)",
    )
    limit: int = Field(
        default=DEFAULT_LINE_LIMIT,
        gt=0,
        description="The maximum number of lines to read",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`ReadFileResult`，字段 `file_path`, `content`, `num_lines`, `start_line`, `requested_offset`, `requested_limit`, `total_lines`, `was_truncated`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class ReadFileResult(BaseModel):
    file_path: str
    content: str
    num_lines: int
    start_line: int
    requested_offset: int | None = None
    requested_limit: int = DEFAULT_LINE_LIMIT
    total_lines: int | None = None
    was_truncated: bool = False
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/read_file.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
