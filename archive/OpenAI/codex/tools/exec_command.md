---
tool: exec_command
harness: codex
source_path: codex-rs/core/src/tools/handlers/shell_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/shell_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `exec_command`

## 1. Description（模型可见描述）

Dynamically constructed: `if options.include_windows_shell_guidance {`

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `cmd` | `string` | No | `-` | Shell command to execute. |
| `workdir` | `string` | No | `-` | Working directory for the command. Defaults to the turn cwd. |
| `tty` | `boolean` | No | `-` | True allocates a PTY for the command; false or omitted uses plain pipes. |
| `yield_time_ms` | `number` | No | `-` |  |
| `max_output_tokens` | `number` | No | `-` | Output token budget. Defaults to 10000 tokens; larger requests may be capped by policy. |
| `shell` | `string` | No | `-` | Shell binary to launch. Defaults to the user's default shell. |
| `login` | `boolean` | No | `-` | Login-shell startup. In PowerShell, false skips profiles. Keep them enabled for profile-defined commands, even unattended. Omit to inherit. |
| `environment_id` | `string` | No | `-` | Environment id from <environment_context>. Omit to use the primary environment. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
pub(crate) fn create_exec_command_tool(options: ExecCommandHandlerOptions) -> ToolSpec {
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
                "Working directory for the command. Defaults to the turn cwd."
                    .to_string(),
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
        (
            "max_output_tokens".to_string(),
            JsonSchema::number(Some(
                "Output token budget. Defaults to 10000 tokens; larger requests may be capped by policy.".to_string(),
            )),
        ),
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
    if options.include_environment_id {
        properties.insert(
            "environment_id".to_string(),
            JsonSchema::string(Some(
                "Environment id from <environment_context>. Omit to use the primary environment."
                    .to_string(),
            )),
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
        }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns text / responses output items without a separate output JSON schema.
