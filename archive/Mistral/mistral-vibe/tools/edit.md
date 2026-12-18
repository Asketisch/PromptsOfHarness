---
tool: edit
harness: mistral-vibe
source_path: vibe/core/tools/builtins/edit.py
evidence_paths:
  - vibe/core/tools/builtins/edit.py
  - vibe/core/tools/builtins/prompts/edit.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `edit`

## 1. Description（模型可见描述）

Exact string replacement in a file. You must `read_file` first. When editing text from `read_file` output, never include any part of the line-number prefix in `old_string` or `new_string`. If `old_string` is not found or matches multiple locations, provide more context to make it unique, or use `replace_all`. If an edit fails, re-read the file before retrying.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to modify |
| `old_string` | `string` | Yes | `-` | The text to replace |
| `new_string` | `string` | Yes | `-` | The text to replace it with (must be different from old_string) |
| `replace_all` | `boolean` | No | `false` | Replace all occurrences of old_string (default false) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class EditArgs(BaseModel):
    file_path: ToolPath = Field(description="The absolute path to the file to modify")
    old_string: str = Field(description="The text to replace")
    new_string: str = Field(
        description="The text to replace it with (must be different from old_string)"
    )
    replace_all: bool = Field(
        default=False,
        description="Replace all occurrences of old_string (default false)",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`EditResult`，字段 `file`, `message`, `old_string`, `new_string`, `_ui_occurrences`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class EditResult(BaseModel):
    file: str
    message: str
    old_string: str
    new_string: str
    # UI hint for the diff renderer; not part of the serialized result contract.
    # One entry per replaced occurrence (replace_all yields several), each as
    # (start_line, old_lines, new_lines) where old/new are the changed snippet
    # expanded to whole lines so the diff shows full lines per occurrence.
    _ui_occurrences: list[tuple[int, str, str]] = PrivateAttr(default_factory=list)

    @property
    def ui_start_lines(self) -> list[int]:
        return [start for start, _, _ in self._ui_occurrences]

    @property
    def ui_occurrences(self) -> list[tuple[int | None, str, str]]:
        if self._ui_occurrences:
            return list(self._ui_occurrences)
        return [(None, self.old_string, self.new_string)]
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/edit.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
