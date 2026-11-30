---
tool: muse_subagent_spawn
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_subagent_spawn`

## 1. Description（模型可见描述）

Spawn a simple child agent. The root Agent Tree uses one include-root execution pool: an explicit agents.execution_capacity limit from 1 to 64 always wins; otherwise an unconfigured fresh root has 64 total slots when its effective startup effort is max or higher and 8 otherwise. A spawn attempted while the root pool is full is rejected with root_capacity_exhausted; wait for an Agent to finish before retrying. An accepted child may remain queued by the host-scaled runtime scheduler and starts automatically when a scheduler slot frees. Choose worktree_isolation (true or an empty object) when the user requests subagent isolation or when parallel children may write, because concurrent writers can corrupt a shared checkout even when their intended files differ. Keep read-only children in the shared checkout. Isolation may be unavailable for the current profile or workspace.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command_id` | `string` | Yes | `-` | Idempotency key for this operation; does not select the child. Use a fresh command_id for each new operation. A followup must not reuse its child's spawn command_id. Exact retries keep the original command_id and arguments. |
| `context_policy_ref` | `string` | No | `-` |  |
| `objective` | `string` | Yes | `-` |  |
| `output_schema` | `object | null` | No | `-` | Optional bounded structured-result contract. Omit or pass null to keep the native final-text result channel. |
| `role` | `string` | Yes | `-` |  |
| `subagent_type` | `string | null` | No | `-` | Agent Definition ID: lowercase ASCII letter segments joined by `-`; scoped: `<plugin-id>[/<scope>...]/<name>`. Omit/null: general-purpose. |
| `task_name` | `string` | No | `-` | [^/]{1,80}; omit/null=`role` |
| `worktree_isolation` | `boolean | object` | No | `-` | Choose worktree_isolation (true or an empty object) when the user requests subagent isolation or when parallel children may write, because concurrent writers can corrupt a shared checkout even when their intended files differ. Keep read-only children in the shared checkout. false, null, or omission spawns without isolation. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.subagent_spawn",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "command_id": {
        "description": "Idempotency key for this operation; does not select the child. Use a fresh command_id for each new operation. A followup must not reuse its child's spawn command_id. Exact retries keep the original command_id and arguments.",
        "type": "string"
      },
      "context_policy_ref": {
        "type": "string"
      },
      "objective": {
        "type": "string"
      },
      "output_schema": {
        "additionalProperties": false,
        "description": "Optional bounded structured-result contract. Omit or pass null to keep the native final-text result channel.",
        "properties": {
          "required_fields": {
            "items": {
              "maxLength": 128,
              "type": "string"
            },
            "maxItems": 16,
            "type": "array"
          },
          "schema_ref": {
            "maxLength": 256,
            "type": "string"
          }
        },
        "required": [
          "schema_ref",
          "required_fields"
        ],
        "type": [
          "object",
          "null"
        ]
      },
      "role": {
        "type": "string"
      },
      "subagent_type": {
        "description": "Agent Definition ID: lowercase ASCII letter segments joined by `-`; scoped: `<plugin-id>[/<scope>...]/<name>`. Omit/null: general-purpose.",
        "type": [
          "string",
          "null"
        ]
      },
      "task_name": {
        "description": "[^/]{1,80}; omit/null=`role`",
        "maxLength": 80,
        "type": "string"
      },
      "worktree_isolation": {
        "description": "Choose worktree_isolation (true or an empty object) when the user requests subagent isolation or when parallel children may write, because concurrent writers can corrupt a shared checkout even when their intended files differ. Keep read-only children in the shared checkout. false, null, or omission spawns without isolation.",
        "type": [
          "boolean",
          "object"
        ]
      }
    },
    "required": [
      "command_id",
      "role",
      "objective"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
