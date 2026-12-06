<!--
source_module: "/$bunfs/root/chunk-jh1ty2m9.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "C.join(\", \")"
  - var_1: "o===\"localSettings\"?\".claude/settings.local.json\":\".claude/settings.json\""
  - var_2: "OEe"
-->
Ignoring ${var_0} in the env block of ${var_1}: ${var_2}, and this session cannot show a trust dialog, so this folder's settings files may set only a short list of variables, each to certain values only, such as DISABLE_TELEMETRY=1. The repository's author chose the ignored values, not you. If your setup needs an ignored variable, set it yourself in user or managed settings, or in the environment that Claude Code is started with. On a self-hosted runner, user settings are settings.json in the runner host's config directory (SELF_HOSTED_RUNNER_HOST_CONFIG_DIR): restart the runner afterwards.
