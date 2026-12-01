<!--
source_module: "/$bunfs/root/chunk-t4e3ct0t.js"
ccVersion: "2.1.333"
-->
@internal Agent-originated: `prompt.fill` reached its core in a headless session (a plugin's `$.prompt.fill`); the app places the text in its composer as the person's draft and answers `{filled}` (false while a dialog holds the keys or the composer is unavailable). Sent only to a client whose ui_attach named `ui_prompt_fill`; unanswered within 5 s resolves `{isFilled: false, refusal: 'unanswered'}`, and unparsable `{isFilled: false}`; an error-shaped reply does not settle it, and over the host's pipes leaves no `refusal`. Over a remote session transport it is sent only while the session service states that the owner's account alone writes to the session, an answer is taken only as a client's own write, at the floor the session's policy enforces, in the owner's own session, and a client that gives no answer in 5 s hands the request to another attached client that named it.
