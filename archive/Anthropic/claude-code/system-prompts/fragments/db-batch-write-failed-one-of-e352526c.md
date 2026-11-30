<!--
source_module: "/$bunfs/root/chunk-bpzsaa2t.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "O(e)"
-->
db batch write failed (${var_0}): one of the writes repeats an operation on a path the server refused earlier (a missing document, a path you may not write, or an invalid argument), and after repeated refused writes to this artifact it is briefly turning such repeats away, whatever data they carry; the batch is atomic, so nothing was written. Do not resend the batch as it is: drop or change the entry that was refused before (the server does not say which; for example, use set to create a document that should exist), or stop
