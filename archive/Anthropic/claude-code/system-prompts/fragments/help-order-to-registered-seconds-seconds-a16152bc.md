<!--
source_module: "/$bunfs/root/chunk-8wasqt2f.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "o"
-->
# HELP ${var_0}_order_to_registered_seconds Seconds from Anthropic issuing this runner's work order (before your spawn-runner hook ran) to Anthropic accepting its registration, by Anthropic's clock unless a proxy rewrites the reply's Date header. No value on a runner whose own credential is not a work order (a fixed-fleet runner's, or a placeholder that a proxy replaces) or without a usable Date header. A runner that registers after the order's lease (--expected-spawn-seconds) is refused and has no value, so a lease that is too short does not show here.
