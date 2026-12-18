---
tool: powershell_sessions
harness: mistral-vibe
source_path: vibe/core/tools/builtins/windows_shell.py
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `powershell_sessions`

## 1. Description（模型可见描述）

List, inspect, kill, or reset managed PowerShell sessions.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `SessionAction` | No | `"list"` | `list` lists this tool family's sessions. `inspect` requires `session_id` and reads one session. `kill` requires `session_id` and terminates exactly that one session. `reset` ignores `session_id` and stops every session in this tool family. |
| `session_id` | `string` | No | `null` | Required for `inspect` and `kill`; ignored for `list` and `reset`. `kill` affects exactly this one session. |
| `clear_logs` | `boolean` | No | `false` | Only used with `reset`; when true, also delete stored logs. |
| `max_bytes` | `number` | No | `null` | Maximum output bytes read before inline decoding. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class BashSessionsArgs(BaseModel):
    action: SessionAction = Field(
        default="list",
        description=(
            "`list` lists this tool family's sessions. `inspect` requires "
            "`session_id` and reads one session. `kill` requires `session_id` "
            "and terminates exactly that one session. `reset` ignores "
            "`session_id` and stops every session in this tool family."
        ),
    )
    session_id: str | None = Field(
        default=None,
        description=(
            "Required for `inspect` and `kill`; ignored for `list` and `reset`. "
            "`kill` affects exactly this one session."
        ),
    )
    clear_logs: bool = Field(
        default=False,
        description="Only used with `reset`; when true, also delete stored logs.",
    )
    max_bytes: int | None = Field(
        default=None,
        gt=0,
        validation_alias=AliasChoices("max_bytes", "max_chars"),
        description="Maximum output bytes read before inline decoding.",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`BashSessionsResult`，字段 `action`, `sessions`, `session`, `output`, `next_cursor`, `truncated`, `message`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class BashSessionsResult(BaseModel):
    action: SessionAction
    sessions: list[SessionInfo] = Field(default_factory=list)
    session: SessionInfo | None = None
    output: str | None = None
    next_cursor: int | None = None
    truncated: bool | None = None
    message: str | None = None
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
