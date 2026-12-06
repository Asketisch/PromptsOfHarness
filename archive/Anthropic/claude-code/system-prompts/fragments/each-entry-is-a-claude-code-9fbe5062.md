<!--
source_module: "/$bunfs/root/chunk-gznrnqsr.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "Ld.BUILTIN_TOOL_NAMES.join(\"`, `\")"
  - var_1: "no.Read.join(\"`, `\")"
  - var_2: "no.Edit.join(\"`, `\")"
  - var_3: "ds.join(\"` and `\")"
  - var_4: "j.COWORK_3P_DOCS_BASE"
  - var_5: "ds.join(\"(\\u2026)` or `\")"
-->
Each entry is a Claude Code tool name (`${var_0}`) or an argument-scoped [permission rule](https://code.claude.com/docs/en/permissions#permission-rule-syntax) such as `Bash(curl *)` or `Edit(//**/*.env)`. A bare name covers every call (a bare `Bash` entry also covers the `PowerShell` tool); a scoped rule covers matching calls in every permission mode, including Auto and bypass. Scopes are matched for `Bash(…)` (a command pattern) and for file paths written as `Read(…)` (covers `${var_1}`) or `Edit(…)` (covers `${var_2}`); other tools take `Tool(<field>:<pattern>)`. `${var_3}` are bare-name only: per-host web access is `coworkEgressAllowedHosts`.

Scoped `Bash(…)` rules apply in Code sessions only; Cowork's shell follows only a bare `Bash` entry. Start absolute file paths with `//`, not `/`: a relative pattern such as `Read(**/.env)` covers only a Code session's project folder and none of Cowork's connected folders. Scoped rules need fleet-wide build support (`disableAutoUpdates` pins builds): an older build passes a scoped entry to Claude Code unchecked. An entry whose pattern contains `)` followed by a space or comma is enforced only through Claude Code's managed-settings channel, so another Claude Code [managed-settings source](${var_4}/code#interaction-with-claude-code%E2%80%99s-own-managed-settings) replaces it unless that source sets `parentSettingsBehavior` to `"merge"`; every other entry is enforced either way.

An unusable entry (a lowercase tool name, an unbalanced parenthesis, a scoped `${var_5}(…)`) is kept, because the deny list is served exactly as written, and raises a configuration warning.
