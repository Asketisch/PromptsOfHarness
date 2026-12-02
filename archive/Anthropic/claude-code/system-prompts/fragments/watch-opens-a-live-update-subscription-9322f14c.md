<!--
source_module: "/$bunfs/root/chunk-hwngz7gd.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "e?\" (a comment sent to Claude reaches this session only while that artifact's status row says auto-replies armed \\u2014 "
  - var_1: "e?\" 'resume_replies' re-enables automatic comment replies that were stopped or paused for the artifact at `url` (they st"
-->
 'watch' opens a live-update subscription to the artifact at `url` so this session keeps track of new versions published elsewhere (by another session, or by someone saving from the page itself; a new version starts no turn and sends no notification)${var_0}; 'unwatch' stops that subscription; 'status' lists this session's artifact watches (pass `url` to check one). Watches live only as long as this session, and only a main-loop session (interactive, SDK, or background) holds one — a subagent, teammate, or print session's publish or 'watch' arms none.${var_1}
