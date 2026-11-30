---
tool: invoke_subagent
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `invoke_subagent`

## 1. Description（模型可见描述）

Launch a subagent. It runs in the background with its own prompt and sends you a message when it completes or needs guidance; there is no need to poll.

Guidelines:
* The subagent is identified by the conversationId returned; message it with the send_message tool.
* Multiple subagents may share a type name; each still gets a unique conversationId.
* If a task continues an existing subagent's work, message that subagent instead of launching a new one.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `TypeName` | `string` | Yes | `-` | Type name of the subagent to invoke. |
| `Role` | `string` | Yes | `-` | A 2-5 word description of the subagent's role. Should read similar to a job title, e.g. 'Codebase Researcher', 'Database Debugger', etc. Should also be detailed enough to distinguish between different subagents who might share similar purposes. |
| `Prompt` | `string` | Yes | `-` | A clear, actionable task description for the subagent. Be specific about what the subagent should do and what information it should return. |
| `Workspace` | `string` | No | `-` | Workspace mode for the subagent. 'inherit' (default) uses the same workspace as the parent. 'branch' creates a new isolated workspace branched or cloned from the parent. 'share' creates a new workspace sharing the parent's underlying repository directory (similar to a git worktree or Mercurial 'hg share'), allowing independent branching without duplicating storage. If omitted, defaults to 'inherit'. |
| `Model` | `string (`inherit`, `flash_lite`, `flash`, `pro`)` | No | `-` | Model for the subagent. 'inherit' (default): Uses your model. Default to 'inherit' unless the user explicitly requests a different model. 'flash_lite': The lightest, fastest model for trivial or high-volume tasks. 'flash': A lighter, faster model for simple tasks. 'pro': A larger model for complex work. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "invoke_subagent",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "TypeName": {
        "type": "string",
        "description": "Type name of the subagent to invoke."
      },
      "Role": {
        "type": "string",
        "description": "A 2-5 word description of the subagent's role. Should read similar to a job title, e.g. 'Codebase Researcher', 'Database Debugger', etc. Should also be detailed enough to distinguish between different subagents who might share similar purposes."
      },
      "Prompt": {
        "type": "string",
        "description": "A clear, actionable task description for the subagent. Be specific about what the subagent should do and what information it should return."
      },
      "Workspace": {
        "type": "string",
        "description": "Workspace mode for the subagent. 'inherit' (default) uses the same workspace as the parent. 'branch' creates a new isolated workspace branched or cloned from the parent. 'share' creates a new workspace sharing the parent's underlying repository directory (similar to a git worktree or Mercurial 'hg share'), allowing independent branching without duplicating storage. If omitted, defaults to 'inherit'."
      },
      "Model": {
        "type": "string",
        "enum": [
          "inherit",
          "flash_lite",
          "flash",
          "pro"
        ],
        "description": "Model for the subagent. 'inherit' (default): Uses your model. Default to 'inherit' unless the user explicitly requests a different model. 'flash_lite': The lightest, fastest model for trivial or high-volume tasks. 'flash': A lighter, faster model for simple tasks. 'pro': A larger model for complex work."
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "TypeName",
      "Role",
      "Prompt"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
