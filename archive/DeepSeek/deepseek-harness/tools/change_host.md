---
tool: change_host
harness: deepseek-harness
source_path: snapshots/session/list-host/tool-schemas.expected.json
evidence_paths:
  - snapshots/session/list-host/tool-schemas.expected.json
  - snapshots/session/worktree-change-host/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `change_host`

## 1. Description（模型可见描述）

Select the host that your following tool calls run on; tool names and parameters stay the same. Tools that do not support the selected host fail; select a host that supports them. Called from a run_code program, the selection applies from the next run_code call, and the program's tool calls stay on its current host.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `host` | `string` | Yes | `-` | Host to run the following tool calls on. Use list_host to find host names. |
| `cwd` | `string` | No | `-` | Directory on the host that relative paths resolve against; relative to the host's last directory. Defaults to the last directory used on that host, at first the one this session was given there. Not accepted for the local host. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "host": {
      "type": "string",
      "description": "Host to run the following tool calls on. Use list_host to find host names."
    },
    "cwd": {
      "type": "string",
      "description": "Directory on the host that relative paths resolve against; relative to the host's last directory. Defaults to the last directory used on that host, at first the one this session was given there. Not accepted for the local host."
    }
  },
  "required": [
    "host"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/list-host/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/worktree-change-host/tool-schemas.expected.json`.
