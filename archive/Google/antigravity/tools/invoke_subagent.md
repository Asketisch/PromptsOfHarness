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

Launch a subagent in the background; it sends you a message when done or blocked, so do not poll.

Guidelines:
* Message a subagent via send_message using its returned conversationId (multiple subagents may share a TypeName; each gets a unique conversationId).
* If a task continues an existing subagent's work, message that subagent instead of launching a new one.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `TypeName` | `string` | Yes | `-` | Type name of the subagent to invoke. |
| `Role` | `string` | Yes | `-` | A distinct 2-5 word job-title role (e.g., 'Codebase Researcher', 'Database Debugger') that differentiates sibling subagents. |
| `Prompt` | `string` | Yes | `-` | Clear task description for the subagent, including what to return. |
| `Workspace` | `string` | No | `-` | Workspace mode (default 'inherit'). 'inherit' uses the parent's workspace. 'branch' creates an isolated workspace branched or cloned from the parent. 'share' creates an isolated workspace sharing the parent's repo storage (where supported). |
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
        "description": "A distinct 2-5 word job-title role (e.g., 'Codebase Researcher', 'Database Debugger') that differentiates sibling subagents."
      },
      "Prompt": {
        "type": "string",
        "description": "Clear task description for the subagent, including what to return."
      },
      "Workspace": {
        "type": "string",
        "description": "Workspace mode (default 'inherit'). 'inherit' uses the parent's workspace. 'branch' creates an isolated workspace branched or cloned from the parent. 'share' creates an isolated workspace sharing the parent's repo storage (where supported)."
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
