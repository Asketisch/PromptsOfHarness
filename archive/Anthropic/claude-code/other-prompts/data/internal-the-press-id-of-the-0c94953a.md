<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal The `press_id` of the press whose own handler's call made this `$.prompt.fill`, awaited by that handler or not: the engine's word, which no plugin's argument and no `prompt.fill` hook can set, change or remove. Sent only to the client whose `client_id` the press carried. Absent in every other case: a fill from a hook, a timer no press's handler set, a field or a pick; a fill from code another plugin's call reached; a fill whose text or placement a `prompt.fill` hook changed; a press whose argument a hook changed before its handler ran; a press that carried no `press_id`, or one and no `client_id`; and an answered press, once a newer press of the same plugin that carried an id is answered too. It speaks for this one write, not for the draft the text lands in. The engine checks neither the age of the id nor how often it is named: that is the host's.
