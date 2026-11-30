<!--
source_module: "/$bunfs/root/chunk-7hmdkcks.js"
ccVersion: "2.1.332"
-->
Usage: claude self-hosted-runner setup [args...]

Interactive wizard: walks you from zero to a working self-hosted runner
environment for Claude Code cloud sessions. Helps you create an environment or use
one you have, starts a local runner, checks that it shows on the Cloud environments
page, and writes a CHEAT-SHEET.md.

With no args, on macOS and Linux, it first asks for the environment key, hides it,
and saves it in a file in your home folder.

Any extra args are passed to the underlying Claude Code session.
