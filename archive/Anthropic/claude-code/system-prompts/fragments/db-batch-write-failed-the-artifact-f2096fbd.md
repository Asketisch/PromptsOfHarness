<!--
source_module: "/$bunfs/root/chunk-dy3jp6b1.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "O(e)"
-->
db batch write failed (${var_0}): the artifact's database refused one of the writes: most often it updates a document that does not exist (update needs an existing one), deletes from a database that has never been written to (nothing to delete), or the database's access rules or your access level do not let you write its path; the batch is atomic, so nothing was written. Read back any document you expected to exist before re-creating it; create documents that should exist with set, and drop the entries that have nothing to do or that you may not write
