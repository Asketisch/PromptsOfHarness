---
tool: bash
harness: mistral-vibe
source_path: vibe/core/tools/builtins/bash.py
evidence_paths:
  - vibe/core/tools/builtins/bash.py
  - vibe/core/tools/builtins/prompts/bash.md
  - vibe/core/tools/builtins/experimental_bash.py
  - vibe/core/tools/builtins/prompts/experimental_bash.md
schema_origin: pydantic
output_contract: pydantic-result-model
---

# `bash`

## 1. Description（模型可见描述）

### Bash

Execute a shell command and return its output.

- Prefer absolute paths. Shell state — working directory, environment variables, functions — does NOT persist between calls; each call starts a fresh shell from the user's profile.
- Prefer the dedicated tools over shell utilities: use `read_file` instead of `cat`/`head`/`tail`, `grep` instead of `grep`/`sed`/`awk` for searching, and `edit`/`write_file` instead of `sed`/`echo` redirects. Only fall back to the shell utility if a dedicated tool genuinely cannot do the task.
- Commands run under a permission model (allow / deny / ask). A denied command means the user declined it — adjust your approach, don't retry the same command verbatim.
- `timeout` is in seconds; omit it for the default (300 unless configured otherwise). The command is killed if it exceeds the timeout; there is no background execution, so avoid launching long-running or blocking processes.

# Git
- Interactive flags (`-i`, e.g. `git rebase -i`, `git add -i`) are not supported in this environment.
- Use the `gh` CLI for GitHub operations (PRs, issues, API).
- Commit or push only when the user asks. If you are on the default branch, create a branch first.
- Do not append your own commit/PR co-authoring footer — the signature is added automatically.

### ExperimentalBash

Use the `bash` tool for shell commands that may run for a while, need ongoing
input, or should remain inspectable after the first tool call.

**Key characteristics:**
- Stateful sessions: each command gets a `session_id`, a PTY, and a durable log file.
- Background handling: use `bash(background=true)` for dev servers, watchers, and long builds that should keep running.
- Soft foreground timeout: `bash(background=false, hard_timeout=false)` waits for `timeout_seconds`, then returns a live session if the command is still running.
- Hard foreground timeout: `bash(..., hard_timeout=true)` kills the process group when `timeout_seconds` expires and reports a timeout error.
- Long polling: `bash_output(cursor=N, wait_seconds=N, max_bytes=N)` waits internally, aggregates output, and returns on process exit, output cap, kill/reset, or wait-window expiration. `cursor` is a byte offset into the log; pass the `next_cursor` from the previous call to resume without re-reading.
- Interactive input: use `bash_stdin(session_id=..., text="...\n")` to press Enter or drive prompts, REPLs, and installers. Use `bash_stdin(control=["ctrl_c"])` for control bytes.
- Session management: `bash_sessions(action="list"|"inspect"|"kill"|"reset")` lists bash sessions, inspects one session, kills exactly one `session_id`, or resets all bash sessions. `inspect` and `kill` require a single `session_id`; `reset` ignores `session_id` (`reset(clear_logs=true)` also deletes stored logs).
- Log files: `bash_log_file(action="read", session_id=...)` reads a session's full output file; `write`/`append` annotate it once the session has exited.
- Spill files: full output is always stored under `~/.vibe/shell-tool/sessions/`.

**Prefer dedicated tools when available:**
- Read files with `read`, not `cat`, `head`, `tail`, or `sed` through bash.
- Search files with `grep`, not `grep`, `find`, or `rg` through bash.
- Edit files with `edit` or `write_file`, not shell redirection or `sed -i`.

**Good uses:**
- Build and test commands such as `npm run build`, `uv run pytest`, and `cargo test`.
- Dev servers and watchers such as `npm run dev`.
- Commands that ask for confirmation or provide a REPL.
- System checks, package manager inspection, and git commands.

**Examples:**
- Long build: `bash(command="npm run build", timeout_seconds=60)`, then `bash_output(session_id=..., cursor=..., wait_seconds=60)`.
- Dev server: `bash(command="npm run dev", background=true)`, then poll with `bash_output(wait_seconds=30)`.
- Prompt: `bash(command="some-installer", timeout_seconds=10)`, then `bash_stdin(text="y\n")` and `bash_output(wait_seconds=10)`.
- Interrupt: `bash_stdin(control=["ctrl_c"])` sends Ctrl-C to the PTY session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The shell command to execute |
| `timeout` | `number` | No | `null` | Override the default command timeout. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```python
class BashArgs(BaseModel):
    command: str = Field(description="The shell command to execute")
    timeout: int | None = Field(
        default=None, description="Override the default command timeout."
    )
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

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/bash.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。

- 工具入参 schema 由 Pydantic 参数模型在运行时生成（`model_json_schema()`）。

- 模型可见描述来自 `vibe/core/tools/builtins/prompts/experimental_bash.md`，由 `BaseTool.get_full_description()` 读取；未连接该文件的工具回退到类上的 `description` 属性。
