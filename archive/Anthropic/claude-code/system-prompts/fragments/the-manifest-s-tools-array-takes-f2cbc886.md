<!--
source_module: "/$bunfs/root/chunk-va8t11e1.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "C"
  - var_1: "k"
  - var_2: "E"
  - var_3: "A"
  - var_4: "L"
  - var_5: "O"
-->
${var_0}${var_1}${var_2}${var_3} The manifest's `tools` array takes the connector's upstream tool names (as returned by ${var_4}), which can differ from the normalized `<toolName>` segment when an upstream name contains `.` or spaces. Every `servers[]` entry needs a non-empty `tools` array naming the tools the page calls — an empty or omitted `tools` list is refused and never means "all tools"; to publish without connector access, leave `mcp` out of `capabilities` (pass `capabilities: {}` to clear a stored declaration) rather than declaring an empty `servers` list.${var_5}
