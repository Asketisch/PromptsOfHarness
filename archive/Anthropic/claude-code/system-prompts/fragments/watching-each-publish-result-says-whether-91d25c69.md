<!--
source_module: "/$bunfs/root/chunk-1263d35p.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "e?' A comment sent to Claude on a watched artifact wakes this session only while that artifact\\'s `status` row says auto"
  - var_1: "Rh"
-->
**Watching**: each publish result says whether this session began arming a watch on that artifact for republishes from elsewhere. Those start no turn and send no notification: some Artifact results open with one line saying a newer version was published, and when one does, Claude fetches the artifact's URL again with `action: "read"` (the artifact, not its local file) and merges its edits onto that version before publishing. When a publish is refused because the artifact changed, Claude follows the refusal, which usually hands it that version to merge. `action: "watch"` with a `url` watches an artifact Claude did not just publish or restarts a stopped watch, `action: "status"` lists this session's watches (or, given a `url`, just that one), and `action: "unwatch"` with `url` stops one; the person can also see and stop them in /tasks.${var_0} ${var_1}
