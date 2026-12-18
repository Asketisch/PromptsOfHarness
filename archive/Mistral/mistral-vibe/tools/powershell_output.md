---
tool: powershell_output
harness: mistral-vibe
source_path: vibe/core/tools/builtins/windows_shell.py
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `powershell_output`

## 1. Description（模型可见描述）

Poll output from a running or completed PowerShell session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `string` | Yes | `-` |  |
| `cursor` | `number` | No | `null` | Byte offset returned by next_cursor. |
| `wait_seconds` | `number` | No | `0` |  |
| `max_bytes` | `number` | No | `null` | Maximum output bytes read before inline decoding. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class BashOutputArgs(BaseModel):
    session_id: str
    cursor: int | None = Field(
        default=None, ge=0, description="Byte offset returned by next_cursor."
    )
    wait_seconds: float = Field(default=0, ge=0)
    max_bytes: int | None = Field(
        default=None,
        gt=0,
        validation_alias=AliasChoices("max_bytes", "max_chars"),
        description="Maximum output bytes read before inline decoding.",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`BashOutputResult`，字段 `session_id`, `status`, `exit_code`, `output`, `next_cursor`, `truncated`, `output_path`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class BashOutputResult(BaseModel):
    session_id: str
    status: Status
    exit_code: int | None = None
    output: str
    next_cursor: int
    truncated: bool
    output_path: str
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
