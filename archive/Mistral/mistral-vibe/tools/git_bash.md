---
tool: git_bash
harness: mistral-vibe
source_path: vibe/core/tools/builtins/git_bash.py
evidence_paths:
  - vibe/core/tools/builtins/git_bash.py
  - vibe/core/tools/builtins/prompts/git_bash_fallback.md
  - vibe/core/tools/builtins/prompts/managed_git_bash.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `git_bash`

## 1. Description（模型可见描述）

### GitBash

The shell tool is named `git_bash` — there is no `bash` tool, and calling `bash` fails.
Commands use POSIX/Git Bash syntax (not cmd.exe).

Use `git_bash` to run a one-off Git Bash command on native Windows and capture
its output.

Usage:
- Each command runs independently in a fresh, stateless Git Bash process.
- Vibe resolves a usable `bash.exe` from PATH, Git for Windows, or standard Git install locations unless a `bash.exe` `shell` override is provided.
- Use POSIX shell syntax and Unix-style command chaining, redirects, variables, and quoting.
- Separate streams: this shell captures two pipes and reports them as `stdout` and `stderr`, so they are not interleaved. Read `exit_code` to tell success from failure.
- Use the `timeout` or `timeout_seconds` parameter to control how long a command may run.
- Prefer the dedicated tools over their shell equivalents:
  - reading files -> `read_file`
  - creating files -> `write_file`; modifying files -> `edit`
  - searching -> `grep`
- Appropriate uses: git operations, running tests and build tools, package management, and quick system checks.

### ExperimentalGitBash

The shell tool is named `git_bash` — there is no `bash` tool, and calling `bash` fails.
Commands use POSIX/Git Bash syntax (not cmd.exe).

Use `git_bash` to run Git Bash commands on native Windows when commands may run
for a while, need ongoing input, or should remain inspectable after the first
tool call.

**Key characteristics:**
- Git Bash only: Vibe resolves a usable `bash.exe` from PATH, Git for Windows, or standard Git install locations unless a `bash.exe` `shell` override is provided.
- This tool uses POSIX shell syntax and Unix-style command chaining, redirects, variables, and quoting.
- Stateful sessions: each command gets a `session_id`, a PTY, and a durable log file.
- Background handling: use `git_bash(background=true)` for dev servers, watchers, and long builds that should keep running.
- Soft foreground timeout: `git_bash(background=false, hard_timeout=false)` waits for `timeout_seconds`, then returns a live session if the command is still running.
- Hard foreground timeout: `git_bash(..., hard_timeout=true)` terminates the process tree when `timeout_seconds` expires and reports a timeout error.
- Long polling: `git_bash_output(cursor=N, wait_seconds=N, max_bytes=N)` waits internally, aggregates output, and returns on process exit, output cap, kill/reset, or wait-window expiration.
- Interactive input: use `git_bash_stdin(session_id=..., text="...\n")` to press Enter or drive prompts. Use `git_bash_stdin(control=["ctrl_c"])` for supported control sequences.
- Session management: `git_bash_sessions(action="list"|"inspect"|"kill"|"reset")` lists Git Bash sessions, inspects one session, kills exactly one `session_id`, or resets all Git Bash sessions. `inspect` and `kill` require a single `session_id`; `reset` ignores `session_id`.
- Log files: `git_bash_log_file(action="read", session_id=...)` reads a session's full output file; `write`/`append` annotate it once the session has exited.
- Spill files: full output is always stored under `~/.vibe/shell-tool/sessions/`.

**Prefer dedicated tools when available:**
- Read files with `read_file`, not `cat`, `sed`, or shell loops.
- Search files with `grep`, not recursive shell commands.
- Edit files with `edit` or `write_file`, not shell redirection or mutation commands.

**Good uses:**
- Build and test commands such as `npm run build`, `uv run pytest`, and `make test`.
- Dev servers and watchers such as `npm run dev`.
- Commands that ask for confirmation or provide a REPL.
- System checks, package manager inspection, and git commands.

**Examples:**
- Long build: `git_bash(command="npm run build", timeout_seconds=60)`, then `git_bash_output(session_id=..., cursor=..., wait_seconds=60)`.
- Dev server: `git_bash(command="npm run dev", background=true)`, then poll with `git_bash_output(wait_seconds=30)`.
- Prompt: `git_bash(command="read -r name; echo answer=$name", timeout_seconds=10, background=true)`, then `git_bash_stdin(text="Ada\n")` and `git_bash_output(wait_seconds=10)`.
- Interrupt: `git_bash_stdin(control=["ctrl_c"])` sends Ctrl-C to the PTY session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | Git Bash command to run. |
| `timeout` | `number` | No | `null` | Backward-compatible timeout override in seconds. |
| `timeout_seconds` | `number` | No | `null` | Foreground wait time before the command is killed. |
| `cwd` | `string` | No | `null` | Working directory override. |
| `env` | `object` | No | `null` | Environment variable overrides. |
| `shell` | `string` | No | `null` | Shell executable override. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class GitBashArgs(BaseModel):
    command: str = Field(description="Git Bash command to run.")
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

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/git_bash_fallback.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/managed_git_bash.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。
