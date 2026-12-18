---
tool: todo
harness: mistral-vibe
source_path: vibe/core/tools/builtins/todo.py
evidence_paths:
  - vibe/core/tools/builtins/todo.py
  - vibe/core/tools/builtins/prompts/todo.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `todo`

## 1. Description（模型可见描述）

Track tasks for the current session. Use for multi-step work, such as a task with three or more distinct steps. Write the list as soon as the steps are known, then keep it current as work progresses: keep exactly one item in_progress, and after each step finishes, mark it completed and the next one in_progress — never save updates for the end. `action: "write"` replaces the full list — include every item you want to keep. Inside a long-running `run_typescript` program, do the same through `tools.vibe.todo` so the list advances while the program runs.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `enum` | Yes | `-` | Required on every call: 'read' to view the current list, or 'write' to replace it |
| `todos` | `array` | No | `null` | Required when action='write': the full todo list, which replaces the previous one |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class TodoArgs(BaseModel):
    action: Literal["read", "write"] = Field(
        description="Required on every call: 'read' to view the current list, or 'write' to replace it"
    )
    todos: list[TodoItem] | None = Field(
        default=None,
        description="Required when action='write': the full todo list, which replaces the previous one",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`TodoResult`，字段 `verb`, `todos`, `total_count`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class TodoResult(BaseModel):
    verb: str
    todos: list[TodoItem]
    total_count: int

    @computed_field
    @property
    def message(self) -> str:
        return f"{self.verb} {self.total_count} todos"
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/todo.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
