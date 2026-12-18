- Comparison / options → markdown table.
- Hierarchy → nested list. Put a file tree in a fenced `text` block; never use box-drawing characters in prose.
- Flow → `A → B → C`. Only when a flow is too complex for one line, use a fenced `mermaid` flowchart; invalid syntax shows an error instead of a diagram.
- Code reference → `path/to/file.py:42`, then a fenced block with a language tag when the code matters.
- Put shell variables and other `$` text in inline code: bare `$…$` renders as math.
- Raw HTML (except `<br>`) shows as literal text. Do not use it.

Diffs, command output, tool calls, and the todo list have their own views. Do not restate them: quote only the lines that matter, and say what changed and why.