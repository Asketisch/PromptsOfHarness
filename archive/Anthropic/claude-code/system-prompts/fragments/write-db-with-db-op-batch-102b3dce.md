<!--
source_module: "/$bunfs/root/chunk-hwngz7gd.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "B7"
  - var_1: "e?\", plus if_version \\u2014 that document's last-read `version`, required for every entry whose document already exists "
  - var_2: "e?\"(a batch with no pinned entry) \":\"\""
-->
write_db with db_op 'batch' only: the writes to apply together, 1-${var_0} entries of {op: 'set'|'update'|'delete', collection, doc_id, and for set/update exactly one of data (inline object) or file_path (a local JSON file)${var_1}}. Each document is addressed at most once and the whole batch body is at most 1 MiB; the batch commits all-or-nothing where the server supports it, else ${var_2}in order one at a time (the result says which). Prefer it over separate write_db calls whenever you write more than a couple of documents.
