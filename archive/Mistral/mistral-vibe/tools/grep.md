---
tool: grep
harness: mistral-vibe
source_path: vibe/core/tools/builtins/grep.py
evidence_paths:
  - vibe/core/tools/builtins/grep.py
  - vibe/core/tools/builtins/prompts/grep.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `grep`

## 1. Description（模型可见描述）

Search file contents with a regex. Returns matching file paths, line numbers, and lines. Use `path` to narrow the search scope.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | The regex pattern to search for in file contents |
| `path` | `string` | No | `"."` | The file or directory to search in. Defaults to the current working directory. |
| `max_matches` | `number` | No | `null` | Override the default maximum number of matches. |
| `use_default_ignore` | `boolean` | No | `true` | Whether to respect .gitignore and .ignore files. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class GrepArgs(BaseModel):
    pattern: str = Field(description="The regex pattern to search for in file contents")
    path: ToolPath = Field(
        default=".",
        description="The file or directory to search in. Defaults to the current working directory.",
    )
    max_matches: int | None = Field(
        default=None, description="Override the default maximum number of matches."
    )
    use_default_ignore: bool = Field(
        default=True, description="Whether to respect .gitignore and .ignore files."
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`GrepResult`，字段 `matches`, `match_count`, `pattern`, `was_truncated`, `cwd`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class GrepResult(BaseModel):
    matches: str
    match_count: int
    pattern: str = ""
    was_truncated: bool = Field(
        description="True if output was cut short by max_matches or max_output_bytes."
    )
    cwd: str = Field(
        default_factory=lambda: str(fallback_cwd()),
        exclude=True,
        description=(
            "Search working directory that relative match paths resolve against. "
            "Excluded from serialization: it feeds parsed_matches only, and the "
            "absolute host path must not reach the model-facing result text."
        ),
    )

    @property
    def parsed_matches(self) -> list[GrepMatch]:
        base = Path(self.cwd)
        results: list[GrepMatch] = []
        for line in self.matches.splitlines():
            if match := GrepMatch.from_output_line(line, base):
                results.append(match)
        return results
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/grep.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
