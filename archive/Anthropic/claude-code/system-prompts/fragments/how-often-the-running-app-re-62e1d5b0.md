<!--
source_module: "/$bunfs/root/chunk-gznrnqsr.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "vc"
  - var_1: "_c"
  - var_2: "wc"
-->
How often the running app re-checks its managed configuration for changes: it re-polls your configuration endpoint with a conditional request, so an unchanged configuration costs one `304` round-trip. A detected change shows the sidebar relaunch card and starts the `relaunchEnforcementHours` window, so a saved change reaches a running app within roughly one interval. Defaults to ${var_0} minutes; each wait is jittered by ±10% so a fleet does not poll in lockstep. Values outside ${var_1}–${var_2} are rejected with a parse error and the default applies.
