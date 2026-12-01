<!--
source_module: "/$bunfs/root/chunk-brektgf2.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "e.index"
  - var_1: "l.indexHolds"
  - var_2: "l.first"
  - var_3: "l.written"
  - var_4: "n"
  - var_5: "l.firstSent"
  - var_6: "l.rest"
  - var_7: "l.onlyOne"
-->
Write the files at those relative paths under one folder in your scratchpad directory (or the working directory), each written directly with your file-writing tool (it creates the folders: no shell step first, never a script that generates the files), in this order: `${var_0}` FIRST, complete, ${var_1} (and its `designSystems` record where a design system is used), then ${var_2}, and publish ${var_3} right away, in one call: ${var_4} ${var_5}, plus any design-system files. Then, without pausing for the user, write ${var_6} and publish them with the same `url` and `root` — all in one more call, or a few files per call as you go (`file_path`: one new file's absolute path, `files`: the other new ones) — each call carrying only files no earlier call sent (each publish keeps the files earlier calls sent); ${var_7} is done after the first call.
