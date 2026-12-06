<!--
source_module: "/$bunfs/root/chunk-vh63a1m4.js"
ccVersion: "2.1.337"
-->
@internal The tool_use blocks of the last message to run, each of a tool named in the turn_handoff entry of the worker external_metadata; all run in one batch, then the model continues once. May be empty, and then nothing runs and no model turn follows: with every call the turn carries answered within it (the last message holding none), the worker appends the turn as history and, once the lines are stored, echoes the last assistant message that holds a call; with stopped, the user stopped the turn before its calls ran. In both cases, when a leading part of the turn is already in the conversation from an earlier delivery, only the rest is appended; where its first assistant message repeats the id of the last one already there, as messages allows, the two are sent to the model as one message.
