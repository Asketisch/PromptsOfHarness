<!--
source_module: "/$bunfs/root/chunk-m8nr38va.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "pds.toLocaleString(\"en-US\")"
  - var_1: "E.toLocaleString(\"en-US\")"
  - var_2: "(E-pds).toLocaleString(\"en-US\")"
  - var_3: "O"
-->
No file was sent: this connector's name is too long for Claude Code to show whole in its approval prompt, and Claude Code asks the user to approve sending files only to a connector it can name in full. The prompt writes the name in quotes: the name the connector was given, then a number such as " (2)" where two connectors' names would otherwise clash. It shows at most ${var_0} characters of that, the two quotes included, counting a plain English letter, digit, space or most punctuation as one, a quote or backslash as two, each of two or more apostrophes or backticks together as six, and an angle bracket or an accented or non-Latin letter as six or more. This name comes to ${var_1}, so the name the connector was given has to lose at least ${var_2} of those characters. Tell the user, and do not retry with a file: a connector's name is set where the connector was added or published, not in Claude Code. ${var_3} A call that sets no file argument is still sent.
