# Mistral / mistral-vibe

来源：[https://github.com/mistralai/mistral-vibe](https://github.com/mistralai/mistral-vibe)，提交：`c3b1461b22133d2b6154b2ad0c54ca74c6c6320b`。

类型：official；许可声明：Apache-2.0

- [组装顺序与加载协议（assembly.md）](assembly.md)

[待核对的候选来源（68）](UNCLASSIFIED.md)

## system-prompts

- [cli.md](system-prompts/cli.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/cli.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [cli-2026-07-v2.md](system-prompts/cli-2026-07-v2.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/cli_2026-07_v2.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [cli-2026-08-v3.md](system-prompts/cli-2026-08-v3.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/cli_2026-08_v3.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [cli-ml4-2026-10-v2.md](system-prompts/cli-ml4-2026-10-v2.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/cli_ml4_2026-10_v2.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [explore.md](system-prompts/explore.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/explore.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [minimal.md](system-prompts/minimal.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/minimal.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [tests.md](system-prompts/tests.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/tests.md) · 产品系统提示词变体。一次会话只启用其中之一，由 `system_prompt_id` 选择；变体之间互斥，不做拼接。
- [layers/agents-doc.md](system-prompts/layers/agents-doc.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/agents_doc.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/project-context.md](system-prompts/layers/project-context.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/project_context.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/dangerous-directory.md](system-prompts/layers/dangerous-directory.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/dangerous_directory.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/session-title.md](system-prompts/layers/session-title.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/session_title.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/turn-summary.md](system-prompts/layers/turn-summary.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/turn_summary.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/vision-describe.md](system-prompts/layers/vision-describe.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/vision_describe.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/worktree-name.md](system-prompts/layers/worktree-name.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/worktree_name.md) · 按需注入的辅助提示词层，由会话运行时在对应场景下单独追加。模板变量保留原样。
- [layers/agent-messages.md](system-prompts/layers/agent-messages.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。
- [layers/agent-tools.md](system-prompts/layers/agent-tools.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。
- [layers/programs.md](system-prompts/layers/programs.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。
- [layers/compaction.md](system-prompts/layers/compaction.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。
- [layers/instructions.md](system-prompts/layers/instructions.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词分组。分组内的模板变量保留原样，由运行时替换。
- [layers/wait-description.md](system-prompts/layers/wait-description.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词常量。
- [layers/discovery-description.md](system-prompts/layers/discovery-description.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词常量。
- [layers/rejected-input-note.md](system-prompts/layers/rejected-input-note.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/default_prompts.json) · Rust 统一 Harness 内核的默认提示词常量。
- [layers/stock-intro.md](system-prompts/layers/stock-intro.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/guidance.rs) · Rust 统一 Harness 内核的系统提示词通用引导句。是否注入取决于 `settings.prompts.guidance`。
- [layers/stock-authorization.md](system-prompts/layers/stock-authorization.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/guidance.rs) · Rust 统一 Harness 内核的系统提示词通用引导句。是否注入取决于 `settings.prompts.guidance`。
- [layers/skills-pointer.md](system-prompts/layers/skills-pointer.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/guidance.rs) · Rust 统一 Harness 内核的系统提示词通用引导句。是否注入取决于 `settings.prompts.guidance`。
- [layers/programmatic-pointer.md](system-prompts/layers/programmatic-pointer.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/prompt/guidance.rs) · Rust 统一 Harness 内核的系统提示词通用引导句。是否注入取决于 `settings.prompts.guidance`。
- [layers/skills-catalog.md](system-prompts/layers/skills-catalog.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/features/skills/prompt.rs) · Rust 内核在系统提示词中渲染的技能规则段与技能目录格式。目录条目由 `catalog_prompt_section()` 在运行时按可加载技能生成。
- [layers/agent-catalog.md](system-prompts/layers/agent-catalog.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/harness/core/src/core/features/subagents/prompts.rs) · Rust 内核在系统提示词中渲染的子代理目录格式与截断规则。目录条目的正文由 `default_prompts.json` 的 `agent_tools` 分组提供。
- [layers/surface-display.md](system-prompts/layers/surface-display.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。
- [layers/surface-response-formats.md](system-prompts/layers/surface-response-formats.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。
- [layers/surface-response-format-opening.md](system-prompts/layers/surface-response-format-opening.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。
- [layers/surface-desktop-identity.md](system-prompts/layers/surface-desktop-identity.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。
- [layers/surface-desktop-rendering.md](system-prompts/layers/surface-desktop-rendering.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。
- [layers/surface-final-message.md](system-prompts/layers/surface-final-message.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/app_server/_surface_instructions.py) · 客户端 surface 区块：由 Vibe CLI、Vibe Desktop 或未知客户端决定，追加在产品提示词之后。

## tools

- [ask_user_question.md](tools/ask_user_question.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/ask_user_question.py) · Ask the user questions with structured options and wait for their answers. Put every blocking decision in this call, one question per decision. A decision is...
  - [调用链证据：vibe/core/tools/builtins/prompts/ask_user_question.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/ask_user_question.md)
- [bash.md](tools/bash.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/bash.py) · Execute a shell command and return its output. - Prefer absolute paths. Shell state — working directory, environment variables, functions — does NOT persist ...
  - [调用链证据：vibe/core/tools/builtins/prompts/bash.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/bash.md)
  - [调用链证据：vibe/core/tools/builtins/experimental_bash.py](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/experimental_bash.py)
  - [调用链证据：vibe/core/tools/builtins/prompts/experimental_bash.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/experimental_bash.md)
- [bash_log_file.md](tools/bash_log_file.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/experimental_bash.py) · Read or annotate managed bash output files.
- [bash_output.md](tools/bash_output.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/experimental_bash.py) · Poll output from a running or completed bash session.
- [bash_sessions.md](tools/bash_sessions.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/experimental_bash.py) · List, inspect, kill, or reset managed bash sessions.
- [bash_stdin.md](tools/bash_stdin.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/experimental_bash.py) · Send input to an interactive bash session.
- [edit.md](tools/edit.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/edit.py) · Exact string replacement in a file. You must `read_file` first. When editing text from `read_file` output, never include any part of the line-number prefix i...
  - [调用链证据：vibe/core/tools/builtins/prompts/edit.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/edit.md)
- [git_bash.md](tools/git_bash.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/git_bash.py) · The shell tool is named `git_bash` — there is no `bash` tool, and calling `bash` fails. Commands use POSIX/Git Bash syntax (not cmd.exe). Use `git_bash` to r...
  - [调用链证据：vibe/core/tools/builtins/prompts/git_bash_fallback.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/git_bash_fallback.md)
  - [调用链证据：vibe/core/tools/builtins/prompts/managed_git_bash.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/managed_git_bash.md)
- [git_bash_log_file.md](tools/git_bash_log_file.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/git_bash.py) · Read or annotate managed Git Bash output files.
- [git_bash_output.md](tools/git_bash_output.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/git_bash.py) · Poll output from a running or completed Git Bash session.
- [git_bash_sessions.md](tools/git_bash_sessions.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/git_bash.py) · List, inspect, kill, or reset managed Git Bash sessions.
- [git_bash_stdin.md](tools/git_bash_stdin.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/git_bash.py) · Send input to an interactive Git Bash session.
- [grep.md](tools/grep.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/grep.py) · Search file contents with a regex. Returns matching file paths, line numbers, and lines. Use `path` to narrow the search scope.
  - [调用链证据：vibe/core/tools/builtins/prompts/grep.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/grep.md)
- [powershell.md](tools/powershell.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/windows_shell.py) · Use `powershell` to run a one-off PowerShell command on native Windows and capture its output. Usage: - Each command runs independently in a fresh, stateless...
  - [调用链证据：vibe/core/tools/builtins/prompts/powershell_fallback.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/powershell_fallback.md)
  - [调用链证据：vibe/core/tools/builtins/prompts/managed_powershell.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/managed_powershell.md)
- [powershell_log_file.md](tools/powershell_log_file.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/windows_shell.py) · Read or annotate managed PowerShell output files.
- [powershell_output.md](tools/powershell_output.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/windows_shell.py) · Poll output from a running or completed PowerShell session.
- [powershell_sessions.md](tools/powershell_sessions.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/windows_shell.py) · List, inspect, kill, or reset managed PowerShell sessions.
- [powershell_stdin.md](tools/powershell_stdin.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/windows_shell.py) · Send input to an interactive PowerShell session.
- [read_file.md](tools/read_file.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/read_file.py) · Read a file. Use absolute paths. For large files, use `offset` and `limit` to page through sections. Use `grep` to find specific content instead of reading s...
  - [调用链证据：vibe/core/tools/builtins/prompts/read_file.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/read_file.md)
- [skill.md](tools/skill.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/skill.py) · Load a specialized skill by name. Follow the returned instructions step by step.
  - [调用链证据：vibe/core/tools/builtins/prompts/skill.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/skill.md)
- [task.md](tools/task.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/task.py) · Launch a subagent for complex multi-step work. Provide a self-contained description. The subagent runs read-only and returns a final message — summarize it t...
  - [调用链证据：vibe/core/tools/builtins/prompts/task.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/task.md)
- [todo.md](tools/todo.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/todo.py) · Track tasks for the current session. Use for multi-step work, such as a task with three or more distinct steps. Write the list as soon as the steps are known...
  - [调用链证据：vibe/core/tools/builtins/prompts/todo.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/todo.md)
- [web_fetch.md](tools/web_fetch.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/web_fetch.py) · Fetch content from a URL, returned as markdown. Read-only.
  - [调用链证据：vibe/core/tools/builtins/prompts/web_fetch.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/web_fetch.md)
- [web_search.md](tools/web_search.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/web_search.py) · Search the web for current information. Returns synthesized answers with cited sources. Use for recent events, updated docs, and version checks. Never includ...
  - [调用链证据：vibe/core/tools/builtins/prompts/web_search.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/web_search.md)
- [write_file.md](tools/write_file.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/write_file.py) · Create a new file. Errors if the file already exists — use `edit` to modify existing files. Prefer editing existing files over creating new ones. Do not proa...
  - [调用链证据：vibe/core/tools/builtins/prompts/write_file.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/builtins/prompts/write_file.md)

## subagents

- [default/prompt.md](subagents/default/prompt.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/agents/models.py) · Vibe's own instructions, model and tools
  - [调用链证据：vibe/agents.py](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/agents.py)
- [default/tool-config.md](subagents/default/tool-config.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/agents/models.py) · Vibe's own instructions, model and tools
  - [调用链证据：vibe/agents.py](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/agents.py)
- [explore/prompt.md](subagents/explore/prompt.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/agents/models.py) · Read-only subagent for codebase exploration
  - [调用链证据：vibe/core/prompts/explore.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/explore.md)
  - [调用链证据：vibe/agents.py](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/agents.py)
- [explore/tool-config.md](subagents/explore/tool-config.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/agents/models.py) · Read-only subagent for codebase exploration
  - [调用链证据：vibe/core/prompts/explore.md](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/prompts/explore.md)
  - [调用链证据：vibe/agents.py](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/agents.py)

## mcp

- [protocol.md](mcp/protocol.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/core/tools/mcp/registry.py) · Mistral Vibe MCP 服务器发现、工具命名与描述拼接协议。

## skills

- [repo-agents/vibe-async/SKILL.md](skills/repo-agents/vibe-async/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.agents/skills/vibe-async/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-agents/vibe-ci-supply-chain/SKILL.md](skills/repo-agents/vibe-ci-supply-chain/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.agents/skills/vibe-ci-supply-chain/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-agents/vibe-cross-platform/SKILL.md](skills/repo-agents/vibe-cross-platform/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.agents/skills/vibe-cross-platform/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-agents/vibe-python-style/SKILL.md](skills/repo-agents/vibe-python-style/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.agents/skills/vibe-python-style/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-agents/vibe-rust-tui/SKILL.md](skills/repo-agents/vibe-rust-tui/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.agents/skills/vibe-rust-tui/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-vibe/instrument-feature-analytics/SKILL.md](skills/repo-vibe/instrument-feature-analytics/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.vibe/skills/instrument-feature-analytics/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-vibe/write-vibe-adr/SKILL.md](skills/repo-vibe/write-vibe-adr/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.vibe/skills/write-vibe-adr/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [repo-vibe/write-vibe-tests/SKILL.md](skills/repo-vibe/write-vibe-tests/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/.vibe/skills/write-vibe-tests/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe/create-plugin/SKILL.md](skills/builtin-vibe/create-plugin/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/builtins/vibe/skills/create-plugin/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe/import/SKILL.md](skills/builtin-vibe/import/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/builtins/vibe/skills/import/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe/skill-creator/SKILL.md](skills/builtin-vibe/skill-creator/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/builtins/vibe/skills/skill-creator/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe/vibe/SKILL.md](skills/builtin-vibe/vibe/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/builtins/vibe/skills/vibe/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe/worktree/SKILL.md](skills/builtin-vibe/worktree/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/builtins/vibe/skills/worktree/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-herdr/herdr/SKILL.md](skills/builtin-herdr/herdr/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/cli/herdr/skills/herdr/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [builtin-vibe-cli/cli/SKILL.md](skills/builtin-vibe-cli/cli/SKILL.md) · [来源](https://github.com/mistralai/mistral-vibe/blob/c3b1461b22133d2b6154b2ad0c54ca74c6c6320b/vibe/plugins/cli/vibe-cli/skills/cli/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。

