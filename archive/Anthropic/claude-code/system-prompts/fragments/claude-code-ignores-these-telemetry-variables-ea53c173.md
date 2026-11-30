<!--
source_module: "/$bunfs/root/chunk-gf6wnm23.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "c"
  - var_1: "g.join(\", \")"
-->
Claude Code ignores these telemetry variables in ${var_0}: ${var_1}. A project's settings files can only turn telemetry off: set OTEL_LOGS_EXPORTER, OTEL_METRICS_EXPORTER, or OTEL_TRACES_EXPORTER to none, or a content variable such as OTEL_LOG_USER_PROMPTS to 0, with the name in upper case. That doesn't work for a variable that managed settings, a --settings file, or the environment you start Claude Code from already sets. If you set them on purpose, set them in your shell, your user settings (~/.claude/settings.json), or managed settings instead.
