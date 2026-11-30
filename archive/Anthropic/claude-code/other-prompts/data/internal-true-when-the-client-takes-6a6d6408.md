<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal True when the client takes later answers: over the remote transport, when its `AbovePrompt`, `BesidePrompt` or shown `Pane` goes stale, the engine may draw the client's newest `ui_render` body for it again (or the `render` a newer ui_press carried) and send the result as a further `control_response` under that request's id, marked `later`, just ahead of the `ui_invalidate` and in the same upload. The notice is sent as ever, and one with no such answer is asked on as before. Held per client like `draws`: a given value replaces the earlier one and an absent field keeps it.
