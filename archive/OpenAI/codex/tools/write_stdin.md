---
tool: write_stdin
harness: codex
source_path: codex-rs/core/src/tools/handlers/shell_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/shell_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: structured-output-schema
---

# `write_stdin`

## 1. Description（模型可见描述）

Writes characters to an existing unified exec session and returns recent output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cmd` | `string` | Yes | `-` | Shell command to execute. |
| `workdir` | `string` | No | `-` | Working directory for the command. Defaults to the turn cwd. |
| `tty` | `boolean` | No | `-` | True allocates a PTY for the command; false or omitted uses plain pipes. |
| `yield_time_ms` | `number` | No | `-` |  |
| `shell` | `string` | No | `-` | Shell binary to launch. Defaults to the user's default shell. |
| `login` | `boolean` | No | `-` | Login-shell startup. In PowerShell, false skips profiles. Keep them enabled for profile-defined commands, even unattended. Omit to inherit. |
| `environment_id` | `string` | No | `-` |  |
| `session_id` | `number` | No | `-` | Identifier of the running unified exec session. |
| `chars` | `string` | No | `-` | Bytes to write to stdin. Defaults to empty, which polls without writing. |
| `yield_time_ms` | `number` | No | `-` | Wait before yielding output. Non-empty writes default to 250 ms and cap at 30000 ms; empty polls wait 5000-300000 ms by default. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
use super::ENVIRONMENT_ID_DESCRIPTION;
use super::LEGACY_ENVIRONMENT_ID_DESCRIPTION;
use super::unified_exec::ExecCommandHandlerOptions;
use codex_tools::JsonSchema;
use codex_tools::ResponsesApiNamespace;
use codex_tools::ResponsesApiNamespaceTool;
use codex_tools::ResponsesApiTool;
use codex_tools::ToolSpec;
use serde_json::Value;
use serde_json::json;
use std::collections::BTreeMap;

pub(super) enum ShellToolContext {
    Direct,
    CodeMode,
}

impl ShellToolContext {
    fn max_output_tokens(self) -> JsonSchema {
        let description = match self {
            Self::Direct => {
                "Output token budget. Defaults to 10000 tokens; larger requests may be capped by policy."
            }
            Self::CodeMode => {
                "Output token budget. If omitted, return all captured output up to policy limits."
            }
        };
        JsonSchema::number(Some(description.to_string()))
    }
}

pub(super) fn create_exec_command_tool(
    options: ExecCommandHandlerOptions,
    context: ShellToolContext,
) -> ToolSpec {
    let yield_time_ms_description = if cfg!(windows) {
        "Maximum time to wait before returning a session ID for a still-running command. Commands that finish sooner return immediately. For ordinary commands, omit this parameter to use the 10000 ms default. Effective range on Windows is 10000-30000 ms."
    } else {
        "Wait before yielding output. Defaults to 10000 ms; effective range is 250-30000 ms."
    };
    let mut properties = BTreeMap::from([
        (
            "cmd".to_string(),
            JsonSchema::string(Some("Shell command to execute.".to_string())),
        ),
        (
            "workdir".to_string(),
            JsonSchema::string(Some(
                "Working directory for the command. Defaults to the turn cwd.".to_string(),
            )),
        ),
        (
            "tty".to_string(),
            JsonSchema::boolean(Some(
                "True allocates a PTY for the command; false or omitted uses plain pipes."
                    .to_string(),
            )),
        ),
        (
            "yield_time_ms".to_string(),
            JsonSchema::number(Some(yield_time_ms_description.to_string())),
        ),
        ("max_output_tokens".to_string(), context.max_output_tokens()),
    ]);
    properties.insert(
        "shell".to_string(),
        JsonSchema::string(Some(
            "Shell binary to launch. Defaults to the user's default shell.".to_string(),
        )),
    );
    properties.insert(
        "login".to_string(),
        JsonSchema::boolean(Some(
            if options.has_powershell {
                "Login-shell startup. In PowerShell, false skips profiles. Keep them enabled for profile-defined commands, even unattended. Omit to inherit."
            } else {
                "Request login-shell startup. Omit to inherit."
            }
            .to_string(),
        )),
    );
    if let Some(description) = options.environment_id_description {
        properties.insert(
            "environment_id".to_string(),
            JsonSchema::string(Some(description.to_string())),
        );
    }
    properties.extend(create_approval_parameters(
        options.exec_permission_approvals_enabled,
    ));

    ToolSpec::Function(ResponsesApiTool {
        name: "exec_command".to_string(),
        description: if options.include_windows_shell_guidance {
            format!(
                "Runs a command in a PTY, returning output or a session ID for ongoing interaction.\n\n{}",
                windows_shell_guidance()
            )
        } else {
            "Runs a command in a PTY, returning output or a session ID for ongoing interaction."
                .to_string()
        },
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(
            properties,
            Some(vec!["cmd".to_string()]),
            Some(false.into()),
        ),
        output_schema: Some(unified_exec_output_schema().into()),
    })
}

pub(super) fn create_write_stdin_tool(context: ShellToolContext) -> ToolSpec {
    let properties = BTreeMap::from([
        (
            "session_id".to_string(),
            JsonSchema::number(Some(
                "Identifier of the running unified exec session.".to_string(),
            )),
        ),
        (
            "chars".to_string(),
            JsonSchema::string(Some(
                "Bytes to write to stdin. Defaults to empty, which polls without writing.".to_string(),
            )),
        ),
        (
            "yield_time_ms".to_string(),
            JsonSchema::number(Some(
                "Wait before yielding output. Non-empty writes default to 250 ms and cap at 30000 ms; empty polls wait 5000-300000 ms by default.".to_string(),
            )),
        ),
        ("max_output_tokens".to_string(), context.max_output_tokens()),
    ]);

    ToolSpec::Function(ResponsesApiTool {
        name: "write_stdin".to_string(),
        description:
            "Writes characters to an existing unified exec session and returns recent output."
                .to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(
            properties,
            Some(vec!["session_id".to_string()]),
            Some(false.into()),
        ),
        output_schema: Some(unified_exec_output_schema().into()),
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit Rust `output_schema` function `unified_exec_output_schema()` attached to `ResponsesApiTool`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
fn unified_exec_output_schema() -> Value {
    json!({
        "type": "object",
        "properties": {
            "chunk_id": {
                "type": "string",
                "description": "Chunk identifier included when the response reports one."
            },
            "wall_time_seconds": {
                "type": "number",
                "description": "Elapsed wall time spent waiting for output in seconds."
            },
            "exit_code": {
                "type": "number",
                "description": "Process exit code when the command finished during this call."
            },
            "session_id": {
                "type": "number",
                "description": "Session identifier to pass to write_stdin when the process is still running."
            },
            "original_token_count": {
                "type": "number",
                "description": "Approximate token count before output truncation."
            },
            "output": {
                "type": "string",
                "description": "Command output text, possibly truncated."
            }
        },
        "required": ["wall_time_seconds", "output"],
        "additionalProperties": false
    })
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- `strict`: `false` (`codex-rs/core/src/tools/spec_plan.rs` controls runtime gating).
