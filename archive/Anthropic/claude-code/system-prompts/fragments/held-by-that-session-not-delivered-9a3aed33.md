<!--
source_module: "/$bunfs/root/chunk-4168mhqz.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "PVt"
  - var_1: "r"
  - var_2: "a"
  - var_3: "e"
  - var_4: "o"
  - var_5: "o"
-->
${var_0} ${var_1} ${var_2} held by that session${var_3}. NOT delivered: its Claude has not seen ${var_4}. Do not report ${var_5} as delivered, do not wait for a reply, and do not resend while held. The usual cause is that the two sessions run in different permission modes: a terminal session then asks its user to approve, but a Claude Desktop or non-interactive session cannot ask, so there the hold expires undelivered unless the modes come to match. A session can also be set to hold every message. Another notice follows on release, denial or expiry. Tell your user what is held and why, or choose another approach.
