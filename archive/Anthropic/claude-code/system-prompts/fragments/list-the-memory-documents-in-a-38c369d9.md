<!--
source_module: "/$bunfs/root/chunk-ec80wazs.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "_S"
-->
List the memory documents in a memory store, sorted by path — each line gives a document's path, size, and last-updated date, but no content (use ${var_0} for that). Pass store (the store's id) to choose the store, path_prefix to list one directory, and the cursor from a previous call to continue a long listing. Call with no arguments at all to list the memory stores available in this session — their ids, a one-line description, whether each is writable or read-only, and the path of each store's index document; that set can change during the session, so re-check it whenever you are unsure which store to use.
