---
tool: github_copy_files
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `github_copy_files`

## 1. Description（模型可见描述）

Copy files from a GitHub repo into this project. Two modes:
- paths: explicit list of file paths (up to 50). Cherry-pick specific assets. Lands at the full repo path.
- path_prefix: copy an entire subfolder (prefix stripped, so docs/guide.md lands as guide.md). Hard 500-file cap after the copy filter (text + image/font assets).

Use paths for single files or when the subfolder is too large. Use ls after to see where files landed.

github_copy_files is for copying files that work AS-IS in this project's raw, bundler-less browser environment: assets and resources (icons, fonts, logos, images), json files, plain html files, css/token stylesheets, and — as the exception, not the rule — truly static js that runs without a build step. Do NOT copy .tsx/.jsx or other source that only works through a bundler: a copied component file cannot run here and just sits in the project as dead weight. To learn a component's structure and values, READ it with github_read_files and lift the exact values (hex codes, spacing scales, font stacks, radii) into the HTML you write. Copy the things the page will actually load; read the things you need to understand.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `owner` | `string` | Yes | `-` | Repository owner (user or organization), e.g. "anthropics" |
| `path_prefix` | `string` | No | `-` | Subfolder to import, e.g. "docs". Must be a folder (not a file). Omit = whole repo (small repos only). Mutually exclusive with paths. |
| `paths` | `string` | No | `-` | Explicit list of file paths to import (up to 50), e.g. ["assets/logo.png", "README.md"]. Mutually exclusive with path_prefix. |
| `ref` | `string` | Yes | `-` | Branch, tag, or commit SHA. Use default_branch from github_list_repos if the repo is listed; otherwise try "main", then "master". |
| `repo` | `string` | Yes | `-` | Repository name (without owner), e.g. "anthropic-cookbook" |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "github_copy_files",
  "parameters": {
    "properties": {
      "owner": {
        "description": "Repository owner (user or organization), e.g. "anthropics"",
        "type": "string"
      },
      "path_prefix": {
        "description": "Subfolder to import, e.g. "docs". Must be a folder (not a file). Omit = whole repo (small repos only). Mutually exclusive with paths.",
        "type": "string"
      },
      "paths": {
        "description": "Explicit list of file paths to import (up to 50), e.g. ["assets/logo.png", "README.md"]. Mutually exclusive with path_prefix.",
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
      "ref"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
