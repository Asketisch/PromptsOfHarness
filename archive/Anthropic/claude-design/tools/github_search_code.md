---
tool: github_search_code
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_search_code`

## 1. Description（模型可见描述）

Grep the repo's text files at a ref for a regex (RE2 syntax — no backreferences or lookaround; case-insensitive unless case_sensitive is set). Returns one row per matching line: path, line number, and the line text. Use this to FIND where something is defined ("class Button", "--color-primary", "border-radius:") instead of listing the whole tree and guessing. To find files by NAME pattern, github_get_tree's regex_filter is cheaper (no file contents are fetched).

Fastest path to a specific component, style token, or string: search for it, then github_read_files the hit paths. The search is bounded (file count, per-file size, a time budget) — when the result carries a coverage note, a low match count is NOT proof of absence; narrow path_prefix and retry.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `case_sensitive` | `boolean` | No | `-` | Default false. |
| `limit` | `integer` | No | `-` | Max result rows (default 200, cap 1000). |
| `owner` | `string` | Yes | `-` | Repository owner (user or organization), e.g. "anthropics" |
| `path_prefix` | `string` | No | `-` | Optional subdirectory to scope the search to. Also bounds the scan, so prefer it on big repos. |
| `query` | `string` | Yes | `-` | RE2 regex to search for, case-insensitive by default. E.g. "class\\s+Button", "--color-primary", "TabBar\|Toolbar". |
| `ref` | `string` | Yes | `-` | Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master". |
| `repo` | `string` | Yes | `-` | Repository name (without owner), e.g. "anthropic-cookbook" |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_search_code",
  "parameters": {
    "properties": {
      "case_sensitive": {
        "description": "Default false.",
        "type": "boolean"
      },
      "limit": {
        "description": "Max result rows (default 200, cap 1000).",
        "type": "integer"
      },
      "owner": {
        "description": "Repository owner (user or organization), e.g. "anthropics"",
        "type": "string"
      },
      "path_prefix": {
        "description": "Optional subdirectory to scope the search to. Also bounds the scan, so prefer it on big repos.",
        "type": "string"
      },
      "query": {
        "description": "RE2 regex to search for, case-insensitive by default. E.g. "class\\s+Button", "--color-primary", "TabBar|Toolbar".",
        "type": "string"
      },
      "ref": {
        "description": "Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master".",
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
      "ref",
      "query"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
