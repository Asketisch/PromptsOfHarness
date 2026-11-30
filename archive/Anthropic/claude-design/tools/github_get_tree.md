---
tool: github_get_tree
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_get_tree`

## 1. Description（模型可见描述）

List entries in a GitHub repo at a ref. path_prefix is resolved server-side BEFORE fetching — pass one for large repos.

depth = directory levels to list relative to path_prefix (default 1, with per-directory deeper counts; depth=3 is right for most browsing). limit caps entries; truncation keeps the shallowest first.

regex_filter keeps only matching paths (RE2 — no backreferences/lookaround). To FIND something: regex_filter + limit=5000 + depth=0 (no cap), e.g. "Button\.tsx$" or "\.(css|scss)$" — fast name-pattern search across the whole tree.

Parsing a pasted github.com URL: github.com/OWNER/REPO/tree/REF/PATH or .../blob/REF/PATH → owner/repo/ref/path. For a bare github.com/OWNER/REPO URL, use the default_branch from github_list_repos as ref (or try "main", then "master"). Pass the URL's path as path_prefix.

The tree shows file NAMES only — to read content, use github_read_files (several at once); to copy assets into the project, use github_copy_files.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `depth` | `integer` | No | `-` | How many directory levels deep to list (relative to path_prefix); 0 = unbounded. Defaults to 1. Use depth=3 for most browsing; use depth=0 with regex_filter and a high limit to find files across the whole tree. |
| `limit` | `integer` | No | `-` | Cap on returned entries; truncation keeps the SHALLOWEST entries first. Defaults to 300. Raise to ~5000 when using regex_filter to search the whole tree. |
| `owner` | `string` | Yes | `-` | Repository owner (user or organization), e.g. "anthropics" |
| `path_prefix` | `string` | No | `-` | Subdirectory to scope to, e.g. "src/components". Omit for repo root. |
| `ref` | `string` | Yes | `-` | Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master". |
| `regex_filter` | `string` | No | `-` | Only return entries whose path matches this regex (e.g. "\\.(css\|scss)$"). Combine with a high limit and depth=0 to find files by name across the repo. |
| `repo` | `string` | Yes | `-` | Repository name (without owner), e.g. "anthropic-cookbook" |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_get_tree",
  "parameters": {
    "properties": {
      "depth": {
        "description": "How many directory levels deep to list (relative to path_prefix); 0 = unbounded. Defaults to 1. Use depth=3 for most browsing; use depth=0 with regex_filter and a high limit to find files across the whole tree.",
        "type": "integer"
      },
      "limit": {
        "description": "Cap on returned entries; truncation keeps the SHALLOWEST entries first. Defaults to 300. Raise to ~5000 when using regex_filter to search the whole tree.",
        "type": "integer"
      },
      "owner": {
        "description": "Repository owner (user or organization), e.g. "anthropics"",
        "type": "string"
      },
      "path_prefix": {
        "description": "Subdirectory to scope to, e.g. "src/components". Omit for repo root.",
        "type": "string"
      },
      "ref": {
        "description": "Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master".",
        "type": "string"
      },
      "regex_filter": {
        "description": "Only return entries whose path matches this regex (e.g. "\\.(css|scss)$"). Combine with a high limit and depth=0 to find files by name across the repo.",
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
      "ref"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
