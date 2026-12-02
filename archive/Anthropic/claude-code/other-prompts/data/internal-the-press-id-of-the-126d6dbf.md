<!--
source_module: "/$bunfs/root/chunk-shv653jw.js"
ccVersion: "2.1.334"
-->
@internal The `press_id` of the press whose own handler's call made this `$.ui.copy`, awaited by that handler or not. Only the engine sets it: no plugin's argument and no `ui.copy` hook can set or change it, and a hook that changes the text or surface removes it. Set only on a request addressed to the client whose `client_id` the press carried. Absent from any other copy: one from a hook, a field, a pick, a timer no press's handler set, or code reached through a plugin's method, its own included; one whose press argument a hook changed before its handler ran; one whose press carried no `press_id` or no `client_id`; and one made once its press and a newer press of the same plugin that carried an id are both answered. The engine checks neither the age of the id nor how often it is named, on copies and fills alike: that is the host's.
