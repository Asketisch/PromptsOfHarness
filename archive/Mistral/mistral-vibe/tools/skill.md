---
tool: skill
harness: mistral-vibe
source_path: vibe/core/tools/builtins/skill.py
evidence_paths:
  - vibe/core/tools/builtins/skill.py
  - vibe/core/tools/builtins/prompts/skill.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `skill`

## 1. Description（模型可见描述）

Load a specialized skill by name. Follow the returned instructions step by step.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | `-` | The name of the skill from available_skills |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class SkillArgs(BaseModel):
    name: str = Field(description="The name of the skill from available_skills")
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`SkillResult`，字段 `name`, `content`, `skill_dir`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class SkillResult(BaseModel):
    name: str = Field(description="The name of the loaded skill")
    content: str = Field(description="The full skill content block")
    skill_dir: str | None = Field(
        default=None, description="Absolute path to the skill directory when available"
    )
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/skill.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
