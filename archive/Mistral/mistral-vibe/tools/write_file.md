---
tool: write_file
harness: mistral-vibe
source_path: vibe/core/tools/builtins/write_file.py
evidence_paths:
  - vibe/core/tools/builtins/write_file.py
  - vibe/core/tools/builtins/prompts/write_file.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `write_file`

## 1. Description（模型可见描述）

Create a new file. Errors if the file already exists — use `edit` to modify existing files. Prefer editing existing files over creating new ones. Do not proactively create documentation or README files.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to write (must be absolute, not relative) |
| `content` | `string` | Yes | `-` | The content to write to the file |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class WriteFileArgs(BaseModel):
    file_path: ToolPath = Field(
        description="The absolute path to the file to write (must be absolute, not relative)"
    )
    content: str = Field(description="The content to write to the file")
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`WriteFileResult`，字段 `file_path`, `bytes_written`, `content`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class WriteFileResult(BaseModel):
    file_path: str
    bytes_written: int
    content: str
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/write_file.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
