<!--
source_module: "/$bunfs/root/chunk-qeqysmdn.js"
ccVersion: "2.1.333"
expressions:
  - var_0: "vo"
  - var_1: "Ee"
  - var_2: "vo"
  - var_3: "YQ()===\"default\"?`  - Use ${wt} tool (if available) for open-ended searches requiring multiple rounds\n`:\"\""
-->
A powerful search tool built on ripgrep

  Usage:
  - ALWAYS use ${var_0} for search tasks. NEVER invoke `grep` or `rg` as a ${var_1} command. The ${var_2} tool has been optimized for correct permissions and access.
  - Supports full regex syntax (e.g., "log.*Error", "function\s+\w+")
  - Filter files with glob parameter (e.g., "*.js", "**/*.tsx") or type parameter (e.g., "js", "py", "rust")
  - Output modes: "content" shows matching lines, "files_with_matches" shows only file paths (default), "count" shows match counts
${var_3}  - Pattern syntax: Uses ripgrep (not grep) - literal braces need escaping (use `interface\{\}` to find `interface{}` in Go code)
  - Multiline matching: By default patterns match within single lines only. For cross-line patterns like `struct \{[\s\S]*?field`, use `multiline: true`
