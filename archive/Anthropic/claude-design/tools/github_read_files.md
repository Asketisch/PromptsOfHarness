---
tool: github_read_files
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_read_files`

## 1. Description（模型可见描述）

Read one or more files from a GitHub repo WITHOUT copying them into the project (text only; binaries report size and tell you to copy them in). Pass several paths at once (up to 20) — reading the README, a theme file, and three components in one call is cheaper than five separate calls.

Good for orientation (README.md, package.json) and for reading component source to copy exact styles/layouts into your recreation.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `owner` | `string` | Yes | `-` | Repository owner (user or organization), e.g. "anthropics" |
| `paths` | `string` | Yes | `-` | List of file paths relative to the repo root, e.g. ["README.md", "src/components/Button.tsx"]. One entry is fine. |
| `ref` | `string` | Yes | `-` | Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master". |
| `repo` | `string` | Yes | `-` | Repository name (without owner), e.g. "anthropic-cookbook" |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_read_files",
  "parameters": {
    "properties": {
      "owner": {
        "description": "Repository owner (user or organization), e.g. "anthropics"",
        "type": "string"
      },
      "paths": {
        "description": "List of file paths relative to the repo root, e.g. ["README.md", "src/components/Button.tsx"]. One entry is fine.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "paths"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
