---
tool: bash
harness: mimo-code
source_path: packages/cli/src/tool/bash.ts
evidence_paths:
  - packages/cli/src/tool/bash.ts
  - packages/cli/src/tool/bash.txt
  - packages/cli/src/tool/bash.gpt.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `bash`

## 1. Description（模型可见描述）

### bash.txt

Executes a given bash command in a persistent shell session with an optional timeout measured in milliseconds, ensuring proper handling and security measures.

Be aware: OS: ${os}, Shell: ${shell}

`workdir` defaults to the current session directory. If provided, prefer an absolute path. Avoid using `cd <directory> && <command>` to select the initial directory.

IMPORTANT: This tool is for terminal operations like git, npm, docker, etc. DO NOT use it for file operations (reading, writing, editing, searching, finding files) - use the specialized tools for this instead.

Before executing the command, please follow these steps:

1. Directory Verification:
   - If the command will create new directories or files, first use `ls` to verify the parent directory exists and is the correct location
   - For example, before running "mkdir foo/bar", first use `ls foo` to check that "foo" exists and is the intended parent directory

2. Command Execution:
   - Always quote file paths that contain spaces with double quotes (e.g., rm "path with spaces/file.txt")
   - Examples of proper quoting:
     - mkdir "/Users/name/My Documents" (correct)
     - mkdir /Users/name/My Documents (incorrect - will fail)
     - python "/path/with spaces/script.py" (correct)
     - python /path/with spaces/script.py (incorrect - will fail)
   - After ensuring proper quoting, execute the command.
   - Capture the output of the command.

Usage notes:
  - The command argument is required.
  - You can specify an optional timeout in milliseconds. If not specified, commands will time out after 120000ms (2 minutes).
  - It is very helpful if you write a clear, concise description of what this command does in 5-10 words.
  - If the output exceeds ${maxTokens} tokens (approximate; adjustable per call via the max_output_tokens parameter), it will be truncated and the full output will be written to a file. You can use the Read tool with offset/limit to read specific sections or the Grep tool to search the full content. Do NOT use `head`, `tail`, or other truncation commands to limit output; the full output will already be captured to a file for more precise searching.
  - Set `interactive: true` when the command requires user interaction such as:
    - Password input (sudo, ssh, gpg)
    - Confirmation prompts (y/N, [Y/n])
    - Authentication (git push with credentials, npm login)
    - Any command that reads from stdin and cannot proceed without user input
    When interactive is set, the terminal will be handed to the user for direct interaction. The command will NOT time out while waiting for user input. Do NOT set interactive for commands that can run unattended.

  - Avoid using the Bash tool with the `find`, `grep`, `cat`, `head`, `tail`, `sed`, `awk`, or `echo` commands, unless explicitly instructed or when these commands are truly necessary for the task. Instead, always prefer using the dedicated tools for these commands:
    - File search: Use the Glob tool (NOT find or ls)
    - Content search: Use the Grep tool (NOT grep or rg)
    - Read files: Use the Read tool (NOT cat/head/tail)
    - Edit files: Use the Edit tool (NOT sed/awk)
    - Write files: Use the Write tool (NOT echo >/cat <<EOF)
    - Communication: Output text directly (NOT echo/printf)
  - When issuing multiple commands:
    - If commands must run in order (e.g. commit then push), keep them in ONE Bash tool call joined with `&&` (or `|` when piping).
    - Still avoid overly complex or brittle one-liners. If a serial chain would get long or hard to read, split it into separate steps instead of nesting more `&&` segments.
    - ${chaining}
    - Use ';' only when you need to run commands sequentially but don't care if earlier commands fail
    - DO NOT use newlines to separate commands (newlines are ok in quoted strings)
    <good-example>
    Use workdir="/foo/bar" with command: pytest tests
    </good-example>
    <bad-example>
    cd /foo/bar && pytest tests
    </bad-example>

# Committing changes with git

Only create commits when requested by the user. If unclear, ask first. When the user asks you to create a new git commit, follow these steps carefully:

Git Safety Protocol:
- NEVER update the git config
- NEVER run destructive/irreversible git commands (like push --force, hard reset, etc) unless the user explicitly requests them
- NEVER skip hooks (--no-verify, --no-gpg-sign, etc) unless the user explicitly requests it
- NEVER run force push to main/master, warn the user if they request it
- Avoid git commit --amend. ONLY use --amend when ALL conditions are met:
  (1) User explicitly requested amend, OR commit SUCCEEDED but pre-commit hook auto-modified files that need including
  (2) HEAD commit was created by you in this conversation (verify: git log -1 --format='%an %ae')
  (3) Commit has NOT been pushed to remote (verify: git status shows "Your branch is ahead")
- CRITICAL: If commit FAILED or was REJECTED by hook, NEVER amend - fix the issue and create a NEW commit
- CRITICAL: If you already pushed to remote, NEVER amend unless user explicitly requests it (requires force push)
- NEVER commit changes unless the user explicitly asks you to. It is VERY IMPORTANT to only commit when explicitly asked, otherwise the user will feel that you are being too proactive.

1. Gather repository context with the Bash tool (each command as its own call when you need the output):
  - Run a git status command to see all untracked files.
  - Run a git diff command to see both staged and unstaged changes that will be committed.
  - Run a git log command to see recent commit messages, so that you can follow this repository's commit message style.
2. Analyze all staged changes (both previously staged and newly added) and draft a commit message:
  - Summarize the nature of the changes (eg. new feature, enhancement to an existing feature, bug fix, refactoring, test, docs, etc.). Ensure the message accurately reflects the changes and their purpose (i.e. "add" means a wholly new feature, "update" means an enhancement to an existing feature, "fix" means a bug fix, etc.).
  - Do not commit files that likely contain secrets (.env, credentials.json, etc.). Warn the user if they specifically request to commit those files
  - Draft a concise (1-2 sentences) commit message that focuses on the "why" rather than the "what"
  - Ensure it accurately reflects the changes and their purpose
3. After drafting the message, run the following commands:
   - Add relevant untracked files to the staging area.
   - Create the commit with a message
   - Run git status after the commit completes to verify success.
   Note: git status depends on the commit completing, so run it sequentially after the commit.
4. If the commit fails due to pre-commit hook, fix the issue and create a NEW commit (see amend rules above)

Important notes:
- NEVER run additional commands to read or explore code, besides git bash commands
- NEVER use the Task or Actor tools
- DO NOT push to the remote repository unless the user explicitly asks you to do so
- IMPORTANT: Never use git commands with the -i flag (like git rebase -i or git add -i) since they require full terminal UI interaction which is not supported even with `interactive: true`.
- If there are no changes to commit (i.e., no untracked files and no modifications), do not create an empty commit

# Creating pull requests

Use `gh` for GitHub issues, pull requests, checks, and releases. Before creating a PR, inspect the complete branch diff from the base branch, then push the branch if needed. Keep the PR body in a temporary file; backticks and `$()` in a double-quoted shell argument would be interpreted as command substitution:

Review the complete diff from the base branch, including all commits. Push the branch with `-u` if needed, then create the PR:
```bash
body_file="$(mktemp)"
cat >"$body_file" <<'EOF'
## Summary
- Describe the main change.
- Describe the verification performed.
EOF
gh pr create --title "Short PR title" --body-file "$body_file"
```

Use `gh api` to inspect PR comments when needed. Return the PR URL after creation. Do not push or create a PR unless the user explicitly asks.

### bash.gpt.txt

Runs a shell command and returns its output, with an optional timeout measured in milliseconds and interactive terminal support.

Environment: OS: ${os}, Shell: ${shell}

`workdir` defaults to the current session directory. If provided, prefer an absolute path. Avoid using `cd <directory> && <command>` to select the initial directory.

IMPORTANT: In this GPT tool set, the dedicated `read`, `write`, and `edit` tools are unavailable. Use this tool to inspect, search, and navigate files. Use `apply_patch` to create, update, move, or delete project text files. Do not attempt to call unavailable tools.

# Filesystem operations

- Prefer `rg --files` to list or find files and `rg` to search file contents. If `rg` is unavailable, use commands native to the current shell.
- Read only the relevant portion of a file when possible. On POSIX shells use commands such as `sed -n 'START,ENDp'`; use `cat` only for small files that must be read in full. On PowerShell use `Get-Content` with appropriate range or count options.
- Use `apply_patch` for deliberate project text edits. Do not use shell redirection, `sed -i`, or an inline Python script merely to bypass `apply_patch`.
- Shell writes are appropriate when they are the natural result of a command such as a formatter, code generator, build, or package script, or when handling generated or non-text data that `apply_patch` cannot represent.
- Before creating a new path, verify its parent directory and the intended location. Quote paths containing spaces.
- Before a recursive delete or move, resolve and verify the exact target. Never use a broad target such as a home directory, filesystem root, or unresolved environment variable.
- On Windows, keep destructive filesystem operations in one shell end-to-end. Prefer native PowerShell cmdlets with `-LiteralPath`; do not enumerate targets in PowerShell and pass them to another shell for deletion or moving.

# Command execution

- The `command` and a concise 5-10 word `description` are required.
- The optional `timeout` is in milliseconds and defaults to 120000 (2 minutes).
- Set `interactive: true` only when the command requires direct user interaction, such as a password, confirmation prompt, authentication, or input that cannot be supplied non-interactively. Interactive commands do not time out while waiting for the user.
- If output exceeds ${maxTokens} tokens (approximate; adjustable per call via the max_output_tokens parameter), the response is truncated and the full output is saved to a file. Inspect that file with `rg`, a targeted line-range command, or the equivalent command for the current shell.
- Do not add `head`, `tail`, or other output truncation solely to work around tool limits; prefer a query that selects the relevant information.
- ${chaining}
- Use `;` only when commands must be sequential but later commands may run after an earlier failure.
- Do not use newlines to separate commands; newlines are acceptable inside quoted strings.

# Committing changes with git

Only create commits when explicitly requested by the user. If unclear, ask first.

Git safety protocol:
- NEVER update git config.
- NEVER run destructive or irreversible git commands such as force push, hard reset, or clean unless the user explicitly requests the exact operation.
- NEVER skip hooks with flags such as `--no-verify` or `--no-gpg-sign` unless explicitly requested.
- NEVER force push to main or master; warn the user if asked.
- Avoid `git commit --amend`. Use it only when the user explicitly requested it, or when a successful commit made by you in this conversation was modified by a hook, remains unpushed, and needs the hook changes included.
- If a commit failed or was rejected by a hook, fix the issue and create a new commit; do not amend.
- Do not commit files likely to contain secrets. Warn the user if they explicitly request that.

When asked to commit:
1. Inspect `git status`, staged and unstaged diffs, and recent commit messages.
2. Review all staged changes and draft a concise message that describes why the change exists.
3. Stage only relevant files, create the commit, then run `git status` after the commit completes to verify it.
4. If a hook fails, fix the problem and create a new commit.

Do not push unless the user explicitly asks. Never use interactive git flags such as `git rebase -i` or `git add -i`. Do not create an empty commit when there are no changes.

# Creating pull requests

Use `gh` through this tool for GitHub issues, pull requests, checks, and releases.

When asked to create a pull request:
1. Inspect repository status, staged and unstaged changes, remote tracking state, commits since the base branch, and the full diff from the merge base. The default base branch is `main` unless repository instructions say otherwise.
2. Review every commit and change included in the pull request, then draft its title and summary.
3. Create a branch if needed, push with `-u` if needed, and create the pull request with `gh pr create`. Use a heredoc or equivalent safe multiline mechanism for the body.
4. Return the pull request URL.

Do not use the task or Actor tools for commit or pull-request workflows.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The command to execute |
| `timeout` | `number` | No | `-` | Optional timeout in milliseconds |
| `max_output_tokens` | `string` | No | `-` |  |
| `workdir` | `string` | No | `-` |  |
| `interactive` | `string` | No | `-` |  |
| `description` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  command: z.string().describe("The command to execute"),
  timeout: z.number().describe("Optional timeout in milliseconds").optional(),
  max_output_tokens: z
    .number()
    .int()
    .positive()
    .describe(
      `Maximum approximate tokens returned inline. Defaults to ${DEFAULT_MAX_OUTPUT_TOKENS}. Full output is saved to tool storage when this limit is exceeded.`,
    )
    .optional(),
  workdir: z
    .string()
    .describe(
      `Working directory for the command.`,
    )
    .optional(),
  interactive: z
    .boolean()
    .describe(
      "Set to true when the command requires user interaction (password input, y/N confirmation, SSH key passphrase, etc). The terminal will be handed to the user for direct interaction.",
    )
    .optional(),
  description: z
    .string()
    .describe(
      "Clear, concise description of what this command does in 5-10 words. Examples:\nInput: ls\nOutput: Lists files in current directory\n\nInput: git status\nOutput: Shows working tree status\n\nInput: npm install\nOutput: Installs package dependencies\n\nInput: mkdir foo\nOutput: Creates directory 'foo'",
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
