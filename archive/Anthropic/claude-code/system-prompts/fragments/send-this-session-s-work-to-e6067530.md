<!--
source_module: "/$bunfs/root/chunk-hhh60eyc.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "Tbe"
-->
# Send this session’s work to a Claude Project

Asks which project the work goes to (a new one, or one of the user’s own), has Claude draft a short brief of the work from the conversation above (what it is, where it stands, what is left) and sends that with the ${var_0} tool, whose confirmation pane shows the brief for approval before anything is created or sent. The project gets the brief as its setup card and this session’s Remote Control id, so its coordinator can read the session when it needs detail. Needs Remote Control on for the session, and offers to turn it on when it is off. With a project first in the arguments (its name in double quotes, its id or its link), the project is named up front. Nothing on this computer is read until the user runs the command.
