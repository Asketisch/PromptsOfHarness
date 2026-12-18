---
tool: web_fetch
harness: mistral-vibe
source_path: vibe/core/tools/builtins/web_fetch.py
evidence_paths:
  - vibe/core/tools/builtins/web_fetch.py
  - vibe/core/tools/builtins/prompts/web_fetch.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `web_fetch`

## 1. Description（模型可见描述）

Fetch content from a URL, returned as markdown. Read-only.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | `-` | The full HTTP or HTTPS URL to fetch content from (must include http:// or https://). |
| `timeout` | `number` | No | `null` | Optional timeout in seconds (max 120). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class WebFetchArgs(BaseModel):
    url: str = Field(
        description="The full HTTP or HTTPS URL to fetch content from (must include http:// or https://)."
    )
    timeout: int | None = Field(
        default=None, ge=1, le=120, description="Optional timeout in seconds (max 120)."
    )
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`WebFetchResult`，字段 `url`, `content`, `content_type`, `was_truncated`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class WebFetchResult(BaseModel):
    url: str
    content: str
    content_type: str
    was_truncated: bool = False
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/web_fetch.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。
