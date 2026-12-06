<!--
source_module: "/$bunfs/root/chunk-vh63a1m4.js"
ccVersion: "2.1.337"
-->
@internal The system line that starts the prompt-cache relay for this conversation: uuid is the line's uuid, and content is the marker, a JSON string whose anchor_line_uuid is the uuid of the first of messages; other fields of the line are ignored. Only a worker that advertises relay_marker: true in turn_handoff_available uses it, on a request that names calls to run, or on a history request (no calls named, not stopped) if the session holds none of its messages yet. It is never a reason to refuse the turn: when the member is not such a line, or the worker does not use the marker, the request is answered as without it.
