---
tool: powershell
harness: mistral-vibe
source_path: vibe/core/tools/builtins/windows_shell.py
evidence_paths:
  - vibe/core/tools/builtins/windows_shell.py
  - vibe/core/tools/builtins/prompts/powershell_fallback.md
  - vibe/core/tools/builtins/prompts/managed_powershell.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `powershell`

## 1. Description（模型可见描述）

### WindowsShell

Use `powershell` to run a one-off PowerShell command on native Windows and
capture its output.

Usage:
- Each command runs independently in a fresh, stateless PowerShell process.
- Vibe resolves `pwsh.exe`, then `powershell.exe`, unless a PowerShell `shell` override is provided.
- `cmd.exe` is not used by this tool.
- Separate streams: this shell captures two pipes and reports them as `stdout` and `stderr`, so they are not interleaved. Read `exit_code` to tell success from failure.
- Use the `timeout` or `timeout_seconds` parameter to control how long a command may run.
- Prefer the dedicated tools over their shell equivalents:
  - reading files -> `read_file`
  - creating files -> `write_file`; modifying files -> `edit`
  - searching -> `grep`
- Appropriate uses: git operations, running tests and build tools, package management, and quick system checks.

### ExperimentalWindowsShell

Use `powershell` to run native Windows PowerShell commands that may run for a
while, need ongoing input, or should remain inspectable after the first tool
call.

**Key characteristics:**
- PowerShell only: Vibe resolves `pwsh.exe`, then `powershell.exe`, unless a PowerShell `shell` override is provided.
- `cmd.exe` is not used by this tool.
- Stateful sessions: each command gets a `session_id`, a PTY, and a durable log file.
- Background handling: use `powershell(background=true)` for dev servers, watchers, and long builds that should keep running.
- Soft foreground timeout: `powershell(background=false, hard_timeout=false)` waits for `timeout_seconds`, then returns a live session if the command is still running.
- Hard foreground timeout: `powershell(..., hard_timeout=true)` terminates the process tree when `timeout_seconds` expires and reports a timeout error.
- Long polling: `powershell_output(cursor=N, wait_seconds=N, max_bytes=N)` waits internally, aggregates output, and returns on process exit, output cap, kill/reset, or wait-window expiration.
- Interactive input: use `powershell_stdin(session_id=..., text="...\n")` to press Enter or drive prompts. Use `powershell_stdin(control=["ctrl_c"])` for supported control sequences.
- Session management: `powershell_sessions(action="list"|"inspect"|"kill"|"reset")` lists PowerShell sessions, inspects one session, kills exactly one `session_id`, or resets all PowerShell sessions. `inspect` and `kill` require a single `session_id`; `reset` ignores `session_id`.
- Log files: `powershell_log_file(action="read", session_id=...)` reads a session's full output file; `write`/`append` annotate it once the session has exited.
- Spill files: full output is always stored under `~/.vibe/shell-tool/sessions/`.

**Prefer dedicated tools when available:**
- Read files with `read_file`, not `Get-Content`, `type`, or `more` through the shell.
- Search files with `grep`, not `Select-String`, `findstr`, or recursive shell commands.
- Edit files with `edit` or `write_file`, not shell redirection or PowerShell mutation commands.

**Good uses:**
- Build and test commands such as `npm run build`, `uv run pytest`, and `dotnet test`.
- Dev servers and watchers such as `npm run dev`.
- Commands that ask for confirmation or provide a REPL.
- System checks, package manager inspection, and git commands.

**Examples:**
- Long build: `powershell(command="npm run build", timeout_seconds=60)`, then `powershell_output(session_id=..., cursor=..., wait_seconds=60)`.
- Dev server: `powershell(command="npm run dev", background=true)`, then poll with `powershell_output(wait_seconds=30)`.
- Prompt: `powershell(command="Read-Host Name", timeout_seconds=10, background=true)`, then `powershell_stdin(text="Ada\n")` and `powershell_output(wait_seconds=10)`.
- Interrupt: `powershell_stdin(control=["ctrl_c"])` sends Ctrl-C to the PTY session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | PowerShell command to run. |
| `timeout` | `number` | No | `null` | Backward-compatible timeout override in seconds. |
| `timeout_seconds` | `number` | No | `null` | Foreground wait time before the command is killed. |
| `cwd` | `string` | No | `null` | Working directory override. |
| `env` | `object` | No | `null` | Environment variable overrides. |
| `shell` | `string` | No | `null` | Shell executable override. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class WindowsShellArgs(BaseModel):
    command: str = Field(description="PowerShell command to run.")
    timeout: int | None = Field(
        default=None, description="Backward-compatible timeout override in seconds."
    )
    timeout_seconds: float | None = Field(
        default=None,
        ge=0,
        description="Foreground wait time before the command is killed.",
    )
    cwd: ToolPath | None = Field(
        default=None, description="Working directory override."
    )
    env: dict[str, str] | None = Field(
        default=None, description="Environment variable overrides."
    )
    shell: str | None = Field(default=None, description="Shell executable override.")
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- 返回值模型：`CapturedShellResult`，字段 `command`, `shell`, `exit_code`, `stdout`, `stderr`。
- 返回值模型：`ExperimentalBashResult`，字段 `command`, `session_id`, `status`, `exit_code`, `shell`, `background`, `output`, `next_cursor`, `truncated`, `output_path`。

<details>
<summary>Raw Output Schema / Return Definition</summary>

```python
class CapturedShellResult(BaseModel):
    """Result of a shell that captures stdout and stderr as two separate pipes."""

    command: str
    shell: str = ""
    exit_code: int = 0
    stdout: str = ""
    stderr: str = ""

    # `model_dump` of a tool result is the `post_tool` hook payload, so dropping
    # this key outright would break hooks that read `tool_output.returncode`.
    @computed_field(description="Deprecated alias for `exit_code`.")
    @property
    def returncode(self) -> int:
        return self.exit_code
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/powershell_fallback.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/managed_powershell.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。
