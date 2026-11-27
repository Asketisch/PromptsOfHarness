## 描述 1

Create a persistent, owner-isolated terminal session from a registered backend type. Use this for shell or REPL state that must survive across tool calls.

## 描述 2

Registered terminal backend type, usually "shell".

## 描述 3

Optional owner-local display name such as "main" or "gdb".

## 描述 4

Initial working directory, relative to the Session current directory when not absolute.

## 描述 5

Terminal session id returned by terminal_open or terminal_list.

## 描述 6

UTF-8 text to write to the terminal.

## 描述 7

Submit Enter after text (default true). Set false for control characters or incomplete REPL input.

## 描述 8

Return a job id immediately; collect with job_output or stop with job_kill.

## 描述 9

Read a bounded page of retained output from a persistent terminal without sending input.

## 描述 10

Terminal session id.

## 描述 11

Newest-relative line offset (default 0).

## 描述 12

Requested line count (default 500; backend caps apply).

## 描述 13

Send an allowed signal to the current foreground process group of a persistent terminal.

## 描述 14

Signal to deliver. Shell-targeted SIGKILL is rejected; use terminal_close.

## 描述 15

Close one persistent terminal and wait until its captured owned process tree is gone.

## 描述 16

List persistent terminal sessions owned by the current agent.
