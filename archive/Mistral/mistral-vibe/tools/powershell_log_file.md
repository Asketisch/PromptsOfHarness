---
tool: powershell_log_file
harness: mistral-vibe
source_path: vibe/core/tools/builtins/windows_shell.py
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `powershell_log_file`

## 1. Description（模型可见描述）

Read or annotate managed PowerShell output files.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `LogAction` | Yes | `-` |  |
| `session_id` | `string` | No | `null` |  |
| `relative_path` | `string` | No | `null` |  |
| `offset` | `number` | No | `0` | Byte offset to start reading. |
| `max_bytes` | `number` | No | `null` | Maximum file bytes read before inline decoding. |
| `content` | `string` | No | `null` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class BashLogFileArgs(BaseModel):
    action: LogAction
    session_id: str | None = None
    relative_path: str | None = None
    offset: int = Field(default=0, ge=0, description="Byte offset to start reading.")
    max_bytes: int | None = Field(
        default=None,
        gt=0,
        validation_alias=AliasChoices("max_bytes", "max_chars"),
        description="Maximum file bytes read before inline decoding.",
    )
    content: str | None = None
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`BashLogFileResult`，字段 `action`, `path`, `content`, `next_cursor`, `truncated`, `bytes_written`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class BashLogFileResult(BaseModel):
    action: LogAction
    path: str
    content: str | None = None
    next_cursor: int | None = None
    truncated: bool | None = None
    bytes_written: int | None = None
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
