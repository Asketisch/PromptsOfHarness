## 工具描述 1

Relative paths resolve from the initial working directory; absolute paths and ~/ home paths are accepted.

## 工具描述 2

Read a text file with optional line range; image files (PNG/JPEG/GIF/WebP) are returned as attached images. Prefer this over shell cat for token efficiency.

## 工具描述 3

Write full content to a file, creating parent directories if missing. Overwrites existing content — for existing files prefer edit_file.

## 工具描述 4

Optional run_command command after a successful file change, including a no-op. Uses the initial working directory and run_command defaults for timeout and output. Approval covers both actions before editing; a denied call makes no change. If the command fails or times out after editing, the file change remains applied: inspect the appended command status. Use a separate run_command for custom cwd, timeout, output limits, or background execution.

## 描述 5

Maximum entries to return

## 描述 6

Include dotfiles and hidden directories

## 描述 7

Glob pattern, e.g. 'src/**/*.ts'

## 描述 8

Maximum files to return

## 描述 9

Regular expression to search for

## 描述 10

Optional glob filter on file names, e.g. '*.ts'

## 描述 11

Lines of context around each match

## 描述 12

Maximum matches to return

## 描述 13

1-based start line

## 描述 14

1-based end line

## 描述 15

Max returned characters

## 描述 16

Full file content

## 描述 17

Literal string to find

## 描述 18

Replacement string

## 描述 19

Replace all matches

## 描述 20

Shell command string

## 描述 21

Output character cap for stdout+stderr

## 描述 22

Start the command detached and return immediately with its pid and a log file capturing stdout+stderr. Use for long-running processes such as dev servers: read the log to confirm readiness, then stop it (and the processes it spawned) with bash_kill or the kill command returned in the result. It keeps running while the user views another conversation and stops when this session is deleted or the app exits; timeout_ms and max_output_chars do not apply.

## 描述 23

Natural-language description of the tool you need

## 描述 24

Maximum number of matching tools to return

## 描述 25

Search registered tools by natural-language intent, tool name, description, and parameter names.

## 描述 26

List one directory with directories first. Prefer this before recursive shell listing.

## 描述 27

Find files by glob pattern, sorted by modification time (newest first). Prefer this over shell find or recursive ls.

## 描述 28

Search file contents with a regular expression. Returns matching file paths, line numbers, and matched lines. Prefer this over shell grep.

## 描述 29

Edit one file by literal search/replace. 'search' must match the current file content exactly and appear exactly once unless replace_all is true.

## 描述 30

Run a non-interactive shell command from the initial working directory by default. Use for tests, builds, formatters, git, and project scripts; prefer dedicated file/search tools for reading and searching.

## 描述 31

Pid from bash_list.

## 描述 32

Stop every background command in this session.

## 描述 33

List the background commands this session started, with pid, status, and log path. Background commands keep running across a session switch and stop when the session is deleted or the app exits.

## 描述 34

Stop background commands this session started. Accepts one pid or `all`. Sends SIGTERM, then SIGKILL after a short grace period. Only the caller's own session's commands can be stopped.
