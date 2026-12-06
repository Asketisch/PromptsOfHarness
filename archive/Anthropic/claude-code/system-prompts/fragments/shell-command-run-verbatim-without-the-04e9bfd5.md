<!--
source_module: "/$bunfs/root/chunk-23hcwkkt.js"
ccVersion: "2.1.337"
-->
Shell command run verbatim, without the model and without permission checks. Trust model matches the local TUI `!cmd` path (no sandbox, no per-command prompt). By default it runs in a one-shot `/bin/sh -c` (Git Bash on Windows, or PowerShell) beside the conversation, which never sees it; on a cloud worker with tengu_cloud_session_shell on it runs as the TUI's `!cmd` does, through the Bash tool (its working directory carries over to later commands and to the model's Bash calls), as a turn of its own, so the model sees the command and its output. The worker refuses some commands with a row saying why (for example a stale one, one over 65,536 characters, one containing control characters, or one sent to a host that does not run them) and skips a duplicate silently (cli/headlessHost/bashCommand.ts).
