---
tool: powershell_stdin
harness: mistral-vibe
source_path: vibe/core/tools/builtins/windows_shell.py
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `powershell_stdin`

## 1. Description（模型可见描述）

Send input to an interactive PowerShell session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `string` | Yes | `-` |  |
| `text` | `string` | No | `null` | UTF-8 text to send exactly as provided. Include \n for Enter. |
| `control` | `array` | No | `default_factory` | Named control sequences to send, for example ctrl_c, ctrl_d, ctrl_z, esc, tab, enter, backspace, up, down, left, right. |
| `bytes_base64` | `string` | No | `null` | Raw bytes to send, encoded as base64. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class BashStdinArgs(BaseModel):
    session_id: str
    text: str | None = Field(
        default=None,
        description="UTF-8 text to send exactly as provided. Include \\n for Enter.",
    )
    control: list[ControlKey] = Field(
        default_factory=list,
        description=(
            "Named control sequences to send, for example ctrl_c, ctrl_d, ctrl_z, "
            "esc, tab, enter, backspace, up, down, left, right."
        ),
    )
    bytes_base64: str | None = Field(
        default=None, description="Raw bytes to send, encoded as base64."
    )

    @model_validator(mode="after")
    def _exactly_one_input(self) -> BashStdinArgs:
        sources = (
            self.text is not None,
            bool(self.control),
            self.bytes_base64 is not None,
        )
        if sum(sources) != 1:
            raise ValueError("provide exactly one of text, control, or bytes_base64")
        return self
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`BashStdinResult`，字段 `session_id`, `bytes_written`, `status`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class BashStdinResult(BaseModel):
    session_id: str
    bytes_written: int
    status: Status
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
