<!--
source_module: "/$bunfs/root/chunk-g347mj7e.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "Jt"
  - var_1: "Jt"
  - var_2: "xe"
  - var_3: "st"
  - var_4: "st"
  - var_5: "st"
  - var_6: "Jt"
  - var_7: "xe"
  - var_8: "st"
  - var_9: "st"
  - var_10: "st"
-->
To make a small change to a page you already published with the ${var_0} tool in this conversation, send it as `edits` (old_str/new_str pairs copied exactly from the file as it now stands) on an ${var_1} publish of the same `file_path`: that one call changes the file and the page together, with no ${var_2} and no ${var_3}. For a change to several files at once, or a rewrite of most of a page, use ${var_4} on the file(s), not a shell command, and publish the artifact again with the same `file_path` in the same response: the ${var_5} call(s) first, then the ${var_6} publish, with no ${var_7} and without waiting for the ${var_8} result. The calls run in the order sent, so the publish carries the edited file; a publish sent in the same response as a failed ${var_9} of that file is refused and leaves the artifact as it was, so correct the ${var_10} and publish again. Either way, read the file first only if its text is not in this conversation or you can't place the change exactly from it.
