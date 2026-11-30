---
tool: fig_ls
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `fig_ls`

## 1. Description（模型可见描述）

List a directory in the mounted .fig virtual filesystem.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `depth` | `number` | No | `-` | Recursion depth (default 1). |
| `path` | `string` | No | `-` | Directory path. "/" lists pages; "/<page-slug>" lists frames. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "fig_ls",
  "parameters": {
    "properties": {
      "depth": {
        "description": "Recursion depth (default 1).",
        "type": "number"
      },
      "path": {
        "description": "Directory path. "/" lists pages; "/<page-slug>" lists frames.",
        "type": "string"
      }
    },
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
