<!--
source_module: "/$bunfs/root/chunk-1qtd0x3y.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "w"
  - var_1: "y"
  - var_2: "b"
  - var_3: "k"
  - var_4: "T"
  - var_5: "A"
-->
${var_0}${var_1}${var_2}${var_3} The manifest's `tools` array takes the connector's upstream tool names (as returned by ${var_4}), which can differ from the normalized `<toolName>` segment when an upstream name contains `.` or spaces. Every `servers[]` entry needs a non-empty `tools` array naming the tools the page calls — an empty or omitted `tools` list is refused and never means "all tools"; to publish without connector access, leave `mcp` out of `capabilities` (pass `capabilities: {}` to clear a stored declaration) rather than declaring an empty `servers` list.${var_5}
