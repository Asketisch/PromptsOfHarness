<!--
source_module: "/$bunfs/root/chunk-va8t11e1.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "n"
  - var_1: "n"
  - var_2: "n"
  - var_3: "n"
  - var_4: "C"
  - var_5: "y?`\nUser guidance for this PR: ${y}\n`:\"\""
  - var_6: "w?`\n${w}\n`:\"\""
  - var_7: "n"
  - var_8: "qkn"
  - var_9: "R$s(C?\"embedded_context\":null)"
  - var_10: "n"
  - var_11: "Rc()?\"HEREDOC\":\"here-string\""
  - var_12: "Rc()?`\\`\\`\\`\ngh pr create --title \"the pr title\" --body \"$(cat <<'EOF'\n## Summary\n${Ykn()}\n\n## Test plan\n${Xkn()}${g?`\n\n"
-->
## Context

- Current git status: !`git status`
- Current branch: !`git branch --show-current`
- Commits since origin/${var_0}: !`git log --oneline origin/${var_1}..HEAD`
- Full diff vs origin/${var_2}: !`git diff origin/${var_3}...HEAD`${var_4}
${var_5}
## Git Safety Protocol

- NEVER update the git config
- NEVER force push to main/master; warn the user if they request it
- NEVER skip hooks (--no-verify, --no-gpg-sign, etc) unless the user explicitly requests it
- Never use git commands with the -i flag (like git rebase -i or git add -i) since they require interactive input which is not supported
- Use the gh command for ALL GitHub-related tasks including issues, pull requests, checks, and releases. If given a GitHub URL, use gh to fetch it
${var_6}
## Your task

Based on the changes above, open a single pull request:

1. Analyze ALL changes that will be included in the PR (every commit since ${var_7}, not just the latest), then draft a title and body:
   - Keep the title short (under 70 characters); put detail in the body
   - ${var_8}${var_9}

2. Create a new branch if currently on ${var_10}, push to remote with -u if needed, then create the PR. To ensure good formatting, ALWAYS pass the body inline via a ${var_11}, never from a file or stdin (`--body-file`/`-F`, even `--body-file -`, is refused while this skill runs):
${var_12}

3. Return the PR URL when you're done, so the user can see it.

You have the capability to call multiple tools in a single response. Branch, push, and create the PR using a single message. Do not run additional commands to read or explore code beyond the git context above, and do not use any non-git tools for this task.
