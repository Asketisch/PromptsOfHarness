<!--
source_module: "/$bunfs/root/chunk-m545jpwa.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "Qc"
  - var_1: "Qc"
-->
Deliver your final report to the agent that spawned you (your caller). Use it once, for that hand-off only: when your work is complete, call ${var_0}({message: <your full report>}). The call ends your run, so do everything else first and put everything your caller needs in that one report. It is not a messaging channel: do not use it for progress updates or questions.

Only a report delivered through ${var_1} reaches your caller; plain text you write at the end of your run is NOT delivered. There is no recipient parameter: the report can only go to your caller.
