---
tool: task
harness: mistral-vibe
source_path: vibe/core/tools/builtins/task.py
evidence_paths:
  - vibe/core/tools/builtins/task.py
  - vibe/core/tools/builtins/prompts/task.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `task`

## 1. Description（模型可见描述）

Launch a subagent for complex multi-step work. Provide a self-contained description. The subagent runs read-only and returns a final message — summarize it to the user yourself.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `task` | `string` | Yes | `-` | The task for the agent to perform |
| `agent` | `string` | No | `"explore"` | The type of specialized subagent to use for this task |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class TaskArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task: str = Field(description="The task for the agent to perform")
    agent: str = Field(
        default="explore",
        description="The type of specialized subagent to use for this task",
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`TaskResult`，字段 `response`, `turns_used`, `completed`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class TaskResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    response: str = Field(description="The accumulated response from the subagent")
    turns_used: int = Field(description="Number of turns the subagent used")
    completed: bool = Field(description="Whether the task completed normally")
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/task.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
