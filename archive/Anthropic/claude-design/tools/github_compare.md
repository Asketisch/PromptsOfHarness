---
tool: github_compare
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_compare`

## 1. Description（模型可见描述）

List the files changed in a GitHub repo between two refs (base...head, like `git diff --name-status` over their merge base — the GitHub compare view; renames include the old path). Drives an incremental sync: base = the last-synced commit (from github.md), head = the tracked branch name; then read or copy the changed files at the same head ref.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `base` | `string` | Yes | `-` | Base commit sha — e.g. the last-sync commit recorded in github.md. |
| `head` | `string` | Yes | `-` | Head ref — branch, tag, or commit sha (typically the tracked branch name). |
| `owner` | `string` | Yes | `-` | Repository owner (user or organization), e.g. "anthropics" |
| `path_prefix` | `string` | No | `-` | Only report changes under this subdirectory, e.g. "src/components". Omit for the whole repo. |
| `repo` | `string` | Yes | `-` | Repository name (without owner), e.g. "anthropic-cookbook" |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_compare",
  "parameters": {
    "properties": {
      "base": {
        "description": "Base commit sha — e.g. the last-sync commit recorded in github.md.",
        "type": "string"
      },
      "head": {
        "description": "Head ref — branch, tag, or commit sha (typically the tracked branch name).",
        "type": "string"
      },
      "owner": {
        "description": "Repository owner (user or organization), e.g. "anthropics"",
        "type": "string"
      },
      "path_prefix": {
        "description": "Only report changes under this subdirectory, e.g. "src/components". Omit for the whole repo.",
        "type": "string"
      },
      "repo": {
        "description": "Repository name (without owner), e.g. "anthropic-cookbook"",
        "type": "string"
      }
    },
    "required": [
      "owner",
      "repo",
      "base",
      "head"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
