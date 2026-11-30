---
tool: grep
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `grep`

## 1. Description（模型可见描述）

Search file contents for a regex pattern (Go RE2 syntax — no backreferences or lookaround). Case-insensitive. Returns each match with its file path, line number, and ±2 lines of surrounding context. Searches up to 3000 files. Returns up to 100 matches — if you hit the cap, narrow the pattern or scope with `path` to drill in.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | No | `-` | Limit search scope: a directory path searches everything under it; a file path searches just that file. Omit to search the whole project. |
| `pattern` | `string` | Yes | `-` | Regex pattern to search for |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "grep",
  "parameters": {
    "properties": {
      "path": {
        "description": "Limit search scope: a directory path searches everything under it; a file path searches just that file. Omit to search the whole project.",
        "type": "string"
      },
      "pattern": {
        "description": "Regex pattern to search for",
        "type": "string"
      }
    },
    "required": [
      "pattern"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
