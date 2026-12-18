---
tool: bash
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/os/bash/bash.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/os/bash/bash.md
  - packages/agent-core-v2/src/agent/tools/os/bash/bash.ts
  - packages/agent-core-v2/src/agent/tools/os/bash/bashTool.ts
schema_origin: markdown-and-zod
output_contract: structured-and-rendered
---

# `bash`

## 1. Description（模型可见描述）

Execute a `${SHELL_NAME}` command. Use this for shell semantics — pipes, env, processes, git, package managers, build/test runners, anything genuinely interactive or multi-step.

**Translate these to a dedicated tool instead:**
- `cat` / `head` / `tail` (known path) → `Read`
- `echo > file` / `cat <<EOF` → `Write`
- `find` / recursive `ls` to locate files by name pattern → `Glob` (plain `ls <known-directory>` is fine for listing a directory)
- `grep` / `rg` (search file contents) → `Grep`
- `echo` / `printf` (talk to the user) → just output text directly

Each call runs in a fresh shell: variables and `cd` do not persist, so pass `cwd` or use absolute paths. stdout and stderr are combined and may be truncated; a non-zero exit ends the output with `Command failed with exit code: N`. Do not run interactive commands or commands that never exit. ${TIMEOUT_GUIDANCE}

${BACKGROUND_GUIDANCE}

- Use `&&` for commands that depend on each other. Issue independent read-only commands (separate `git show`, `ls`, or status checks) as parallel Bash calls in one response instead of chaining them or stitching their output with `echo` separators.
- Avoid `..` paths outside the working directory, and do not modify files outside it unless explicitly instructed.
- Do not use superuser privileges unless explicitly instructed. Run git-mutating commands such as `git commit`, `git push`, `git reset`, and `git rebase` only when the user asks for them.
- Command availability depends on the host; run `which <command>` before relying on an uncommon one. For GitHub work (PRs, issues, CI runs, API queries), prefer the `gh` CLI when installed.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The command to execute. |
| `cwd` | `string` | No | `-` |  |
| `timeout` | `string` | No | `DEFAULT_TIMEOUT_S` |  |
| `description` | `string` | No | `-` |  |
| `run_in_background` | `string` | No | `-` | Whether to run the command as a background task. |
| `disable_timeout` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    command: z.string().min(1, 'Command cannot be empty.').describe('The command to execute.'),
    cwd: z
      .string()
      .optional()
      .describe(
        "The working directory in which to run the command. When omitted, the command runs in the session's working directory.",
      ),
    timeout: z
      .number()
      .int()
      .positive()
      .default(DEFAULT_TIMEOUT_S)
      .describe(
        `Optional timeout in seconds for the command to execute. Foreground default ${String(DEFAULT_TIMEOUT_S)}s, max ${String(MAX_TIMEOUT_S)}s. Background commands have no timeout by default; pass timeout on a run_in_background command to set a custom background limit (max ${String(MAX_BACKGROUND_TIMEOUT_S)}s).`,
      )
      .optional(),
    description: z
      .string()
      .optional()
      .describe(
        'A short description for the background task. Required when run_in_background is true.',
      ),
    run_in_background: z
      .boolean()
      .optional()
      .describe('Whether to run the command as a background task.'),
    disable_timeout: z
      .boolean()
      .optional()
      .describe(
        'If true, do not apply a timeout to a background command. Background commands already have no timeout by default, so this is only needed to override a configured timeout.',
      ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Zod `*OutputSchema` declared alongside tool definition.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
z.object({
  exitCode: z.number().int(),
  stdout: z.string(),
  stderr: z.string(),
})
```

</details>
